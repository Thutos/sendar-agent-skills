import copy
import json
import unittest
from check import ROOT, audit, errors


class SchemaAuditTests(unittest.TestCase):
    def test_frozen_candidate_exposes_conflict(self):
        result = audit()
        self.assertTrue(result['results']['plugin']['valid'])
        self.assertFalse(result['results']['mcp']['valid'])
        self.assertFalse(result['portable_schema_pass'])
        self.assertIsNone(result['host_test'])
        self.assertFalse(result['official_submission'])

    def test_extensions_are_conflict_not_transport(self):
        schema = json.loads((ROOT / 'mcp.schema.json').read_text())
        original = json.loads((ROOT.parent / 'package/mcp.json').read_text())
        candidate = copy.deepcopy(original)
        del candidate['mcpServers']['sendar']['extensions']
        self.assertEqual(errors(schema, candidate), [])
        self.assertIn('auth', original['mcpServers']['sendar']['extensions']['com.openai'])
        candidate['mcpServers']['sendar']['type'] = 'invented'
        self.assertTrue(errors(schema, candidate))
