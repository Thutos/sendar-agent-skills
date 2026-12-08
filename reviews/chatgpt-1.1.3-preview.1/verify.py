"""Offline frozen-candidate verification, not host or portal acceptance."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile


def validate_auth(auth):
    assert auth['type'] == 'oauth'
    assert auth['client'] == {'mode': 'dcr'}
    for field, suffix in [('authorizationUrl', 'authorize'), ('tokenUrl', 'token'), ('registrationUrl', 'register')]:
        assert auth.get(field) == 'https://sendar.app/api/agent-oauth/' + suffix, 'OAuth endpoint missing or incorrect: ' + field


def verify(root):
    root = Path(root)
    inventory = json.loads((root / 'inventory.json').read_text())
    archive = root / inventory['archive']
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == inventory['archive_sha256'], 'archive hash mismatch'
    expected = inventory['files']
    actual = {str(p.relative_to(root / 'package')) for p in (root / 'package').rglob('*') if p.is_file()}
    assert actual == set(expected), 'source inventory mismatch'
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        names = [i.filename for i in entries]
        assert len(names) == len(set(names)), 'duplicate entries'
        assert set(names) == set(expected), 'archive inventory mismatch'
        for entry in entries:
            path = PurePosixPath(entry.filename)
            assert not path.is_absolute() and '..' not in path.parts and '\\' not in entry.filename, 'unsafe path'
            assert (entry.external_attr >> 16) & 0o170000 != 0o120000, 'symlink'
            data = z.read(entry)
            assert hashlib.sha256(data).hexdigest() == expected[entry.filename], 'entry hash mismatch'
            assert (root / 'package' / entry.filename).read_bytes() == data, 'source bytes mismatch'
    plugin = json.loads((root / 'package/plugin.json').read_text())
    assert plugin['version'] == inventory['version'] == '1.1.3-preview.1'
    review = plugin['extensions']['com.openai']['review']['test_cases']
    assert len(review['positive']) == 5 and len(review['negative']) == 3
    assert [c['tools_triggered'] for c in review['positive']] == ['get_setup_status', 'list_domains', 'list_templates', 'list_emails', 'preview_email']
    assert len(list((root / 'package/skills').glob('*/SKILL.md'))) == 4
    mcp = json.loads((root / 'package/mcp.json').read_text())['mcpServers']['sendar']
    assert mcp['url'] == 'https://sendar.app/api/mcp'
    validate_auth(mcp['extensions']['com.openai']['auth'])
    return {'result': 'pass', 'version': inventory['version'], 'archive_sha256': inventory['archive_sha256'], 'verified_files': len(expected), 'host_test': None, 'official_submission': False}


if __name__ == '__main__':
    print(json.dumps(verify(Path(__file__).resolve().parent), indent=2))
