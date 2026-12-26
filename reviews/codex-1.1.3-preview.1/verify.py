"""Offline frozen-candidate verification. No authentication, execution or network."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parent
inventory = json.loads((root / "inventory.json").read_text())
archive = root / "sendar-codex-review-1.1.3-preview.1.zip"
assert hashlib.sha256(archive.read_bytes()).hexdigest() == inventory["archive_sha256"]
files = {p.relative_to(root / "package").as_posix(): p.read_bytes()
         for p in (root / "package").rglob("*") if p.is_file()}
assert set(files) == set(inventory["files"])
with ZipFile(archive) as z:
    names = z.namelist()
    assert len(names) == len(set(names)) and set(names) == set(files)
    for name, data in files.items():
        assert hashlib.sha256(data).hexdigest() == inventory["files"][name], name
        assert z.read(name) == data, name
manifest = json.loads(files[".codex-plugin/plugin.json"])
assert manifest["version"] == inventory["version"] == "1.1.3-preview.1"
assert json.loads(files[manifest["mcpServers"].removeprefix("./")]) == {
    "mcpServers": {"sendar": {"type": "http", "url": "https://sendar.app/api/mcp"}}}
assert len([n for n in files if n.startswith("skills/") and n.endswith("/SKILL.md")]) == 4
print(json.dumps({"result": "PASS", "files": len(files), "version": inventory["version"],
                  "archive_sha256": inventory["archive_sha256"], "host_acceptance": False,
                  "official_submission": False, "real_email_sends": 0}, indent=2))
