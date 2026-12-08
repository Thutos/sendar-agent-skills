import json
import copy
import shutil
import tempfile
import unittest
from pathlib import Path
from verify import verify, validate_auth

ROOT = Path(__file__).resolve().parent

class FrozenCandidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'candidate'
        shutil.copytree(ROOT, self.root)

    def test_original(self):
        self.assertEqual(verify(self.root)['verified_files'], 10)

    def test_modified_archive_rejected(self):
        archive = self.root / 'sendar-chatgpt-review-1.1.3-preview.1.zip'
        archive.write_bytes(archive.read_bytes() + b'altered')
        with self.assertRaisesRegex(AssertionError, 'archive hash'):
            verify(self.root)

    def test_modified_source_rejected(self):
        (self.root / 'package/mcp.json').write_text('{}')
        with self.assertRaisesRegex(AssertionError, 'source bytes'):
            verify(self.root)

    def test_unexpected_file_rejected(self):
        (self.root / 'package/unexpected.txt').write_text('unexpected')
        with self.assertRaisesRegex(AssertionError, 'source inventory'):
            verify(self.root)

    def test_missing_file_rejected(self):
        (self.root / 'package/plugin.json').unlink()
        with self.assertRaisesRegex(AssertionError, 'source inventory'):
            verify(self.root)

class OAuthSubmissionTests(unittest.TestCase):
    def setUp(self):
        self.auth = json.loads((ROOT / 'package/mcp.json').read_text())['mcpServers']['sendar']['extensions']['com.openai']['auth']

    def test_current_endpoints(self):
        validate_auth(self.auth)

    def test_missing_each_required_endpoint(self):
        for field in ['authorizationUrl', 'tokenUrl', 'registrationUrl']:
            with self.subTest(field=field):
                auth = copy.deepcopy(self.auth)
                del auth[field]
                with self.assertRaisesRegex(AssertionError, 'OAuth endpoint'):
                    validate_auth(auth)

    def test_non_https_or_wrong_origin_rejected(self):
        for value in ['http://sendar.app/api/agent-oauth/token', 'https://example.com/token']:
            auth = copy.deepcopy(self.auth)
            auth['tokenUrl'] = value
            with self.assertRaisesRegex(AssertionError, 'OAuth endpoint'):
                validate_auth(auth)

if __name__ == '__main__':
    unittest.main()
