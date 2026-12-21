"""Metadata-only release check against prior frozen public candidate."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / 'chatgpt-1.1.4-preview.1'
for name in ('plugin', 'mcp'):
    schema = json.loads((OLD / 'schema-audit' / (name + '.schema.json')).read_text())
    new = json.loads((ROOT / 'package' / (name + '.json')).read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(new)
old = json.loads((OLD / 'package/plugin.json').read_text())
new = json.loads((ROOT / 'package/plugin.json').read_text())
assert new['version'] in new['extensions']['com.openai']['publication']['release_notes']
for doc in (old, new):
    doc.pop('version')
    doc['extensions']['com.openai'].pop('publication')
assert old == new, 'unexpected plugin payload change'
for p in (OLD / 'package').rglob('*'):
    if p.is_file() and p.name not in ('plugin.json', 'README.md'):
        assert p.read_bytes() == (ROOT / 'package' / p.relative_to(OLD / 'package')).read_bytes()
print(json.dumps({'schema_validation': 'PASS both 1.1.0 schemas', 'payload_preservation': 'PASS', 'release_notes_version': 'PASS', 'host_test': None, 'official_submission': False}))
