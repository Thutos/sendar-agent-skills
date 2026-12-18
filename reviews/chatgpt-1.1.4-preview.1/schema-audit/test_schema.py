import copy
import json
from pathlib import Path
import unittest
from check import errors, audit

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parents[1] / 'chatgpt-1.1.3-preview.1'

class PublishedSchemaTests(unittest.TestCase):
    def test_published_schemas_accept_candidate(self):
        self.assertTrue(audit()['portable_schema_pass'])

    def test_auth_extensions_rejected_by_prior_schema(self):
        schema = json.loads((OLD / 'schema-audit/mcp.schema.json').read_text())
        old = json.loads((OLD / 'package/mcp.json').read_text())
        self.assertTrue(errors(schema, old))

    def test_only_version_schema_and_readme_changed(self):
        package = ROOT.parent / 'package'
        for name in ['plugin', 'mcp']:
            old = json.loads((OLD / 'package' / (name + '.json')).read_text())
            new = json.loads((package / (name + '.json')).read_text())
            old.pop('$schema'); new.pop('$schema')
            if name == 'plugin':
                old.pop('version'); new.pop('version')
            self.assertEqual(old, new)
        for p in (OLD / 'package').rglob('*'):
            if p.is_file() and p.name not in ['plugin.json', 'mcp.json', 'README.md']:
                self.assertEqual(p.read_bytes(), (package / p.relative_to(OLD / 'package')).read_bytes())

    def test_malformed_extensions_rejected(self):
        schema = json.loads((ROOT / 'mcp.schema.json').read_text())
        candidate = json.loads((ROOT.parent / 'package/mcp.json').read_text())
        for invalid in [[], 'oauth', {'com.openai': 'oauth'}]:
            doc = copy.deepcopy(candidate)
            doc['mcpServers']['sendar']['extensions'] = invalid
            self.assertTrue(errors(schema, doc))

if __name__ == '__main__':
    unittest.main()
