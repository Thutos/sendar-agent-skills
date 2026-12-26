import copy
import json
from pathlib import Path
import unittest
from verify import validate_mcp, verify


class SubmissionAuthTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parent
        self.mcp = json.loads((self.root/'package/.mcp.json').read_text())

    def test_frozen_package_and_prior_payload(self):
        self.assertEqual(verify(self.root)['files'], 10)

    def test_required_fields_cannot_be_omitted(self):
        for field in ['type', 'client', 'authorizationUrl', 'tokenUrl', 'registrationUrl']:
            with self.subTest(field=field):
                value = copy.deepcopy(self.mcp)
                del value['mcpServers']['sendar']['extensions']['com.openai']['auth'][field]
                with self.assertRaises(AssertionError):
                    validate_mcp(value)

    def test_insecure_or_wrong_origin_endpoints_rejected(self):
        for field in ['authorizationUrl', 'tokenUrl', 'registrationUrl']:
            for url in ['http://sendar.app/api/agent-oauth/token', 'https://example.com/oauth']:
                with self.subTest(field=field, url=url):
                    value = copy.deepcopy(self.mcp)
                    value['mcpServers']['sendar']['extensions']['com.openai']['auth'][field] = url
                    with self.assertRaises(AssertionError):
                        validate_mcp(value)

    def test_no_implicit_new_scopes_or_secret_headers(self):
        for field, value in [('headers', {'Authorization': 'Bearer synthetic'}), ('env', {'TOKEN': 'synthetic'})]:
            bad = copy.deepcopy(self.mcp)
            bad['mcpServers']['sendar'][field] = value
            with self.assertRaises(AssertionError):
                validate_mcp(bad)
        bad = copy.deepcopy(self.mcp)
        bad['mcpServers']['sendar']['extensions']['com.openai']['auth']['defaultScopes'] = ['email:send']
        with self.assertRaises(AssertionError):
            validate_mcp(bad)


if __name__ == '__main__':
    unittest.main()
