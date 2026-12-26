"""Frozen Codex compatibility package checks; no network or authentication."""
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


def validate_mcp(value):
    server = value['mcpServers']['sendar']
    assert set(server) == {'type', 'url', 'extensions'}, 'unexpected server settings'
    assert server['type'] == 'http'
    assert server['url'] == 'https://sendar.app/api/mcp'
    auth = server['extensions']['com.openai']['auth']
    assert auth == {
        'type': 'oauth', 'client': {'mode': 'dcr'},
        'authorizationUrl': 'https://sendar.app/api/agent-oauth/authorize',
        'tokenUrl': 'https://sendar.app/api/agent-oauth/token',
        'registrationUrl': 'https://sendar.app/api/agent-oauth/register',
    }, 'missing or changed public OAuth configuration'


def verify(root):
    root = Path(root)
    inventory = json.loads((root/'inventory.json').read_text())
    archive = root/inventory['archive']
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == inventory['archive_sha256']
    files = {p.relative_to(root/'package').as_posix(): p.read_bytes()
             for p in (root/'package').rglob('*') if p.is_file()}
    assert set(files) == set(inventory['files'])
    with ZipFile(archive) as z:
        names = z.namelist()
        assert len(names) == len(set(names)) and set(names) == set(files)
        for entry in z.infolist():
            path = PurePosixPath(entry.filename)
            assert not path.is_absolute() and '..' not in path.parts and '\\' not in entry.filename
            assert (entry.external_attr >> 16) & 0o170000 != 0o120000
            data = files[entry.filename]
            assert hashlib.sha256(data).hexdigest() == inventory['files'][entry.filename]
            assert z.read(entry) == data
    manifest = json.loads(files['.codex-plugin/plugin.json'])
    assert manifest['version'] == inventory['version'] == '1.1.4-preview.1'
    assert manifest['skills'] == './skills/' and manifest['mcpServers'] == './.mcp.json'
    validate_mcp(json.loads(files['.mcp.json']))
    prior = root.parent/'codex-1.1.3-preview.1/package'
    assert set(files) == {p.relative_to(prior).as_posix() for p in prior.rglob('*') if p.is_file()}
    for name, data in files.items():
        if name not in {'.codex-plugin/plugin.json', '.mcp.json', 'README.md'}:
            assert data == (prior/name).read_bytes(), 'unchanged payload drift'
    old = json.loads((prior/'.codex-plugin/plugin.json').read_text())
    assert manifest['extensions']['com.openai']['review'] == old['extensions']['com.openai']['review']
    assert manifest['interface'] == old['interface']
    assert len([n for n in files if n.startswith('skills/') and n.endswith('/SKILL.md')]) == 4
    return {'result': 'PASS', 'version': inventory['version'], 'files': len(files),
            'archive_sha256': inventory['archive_sha256'], 'host_acceptance': False,
            'official_submission': False, 'real_email_sends': 0}


if __name__ == '__main__':
    print(json.dumps(verify(Path(__file__).resolve().parent), indent=2))
