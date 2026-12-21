import shutil
import tempfile
import unittest
from pathlib import Path
from verify import verify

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
        archive = self.root / 'sendar-chatgpt-review-1.1.2-preview.1.zip'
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

if __name__ == '__main__':
    unittest.main()
