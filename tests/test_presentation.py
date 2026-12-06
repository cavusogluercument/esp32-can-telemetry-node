import struct
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class PresentationTests(unittest.TestCase):
    def test_preview_dimensions(self):
        data = (ROOT/'assets/social-preview.png').read_bytes()
        self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II', data[16:24]), (1280,640))
    def test_readme_status(self):
        readme = (ROOT/'README.md').read_text()
        self.assertIn('assets/social-preview.png',readme)
        self.assertIn('Not automotive-qualified',readme)
        self.assertIn('remote CI',readme)
