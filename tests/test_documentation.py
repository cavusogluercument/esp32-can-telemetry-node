import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class DocumentationTests(unittest.TestCase):
    def test_documentation_links(self):
        for path in [ROOT/'README.md', ROOT/'software/README.md', ROOT/'firmware/README.md', *[ROOT/'docs'/n for n in ('INDEX.md','USER_GUIDE.md','API_REFERENCE.md','FIRMWARE_DESIGN.md','TROUBLESHOOTING.md','VALIDATION_STATUS.md')]]:
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if '://' not in link and not link.startswith('#'):
                    self.assertTrue((path.parent/link.split('#')[0]).exists(), (path,link))
    def test_csv_schema_documented(self):
        from software.data_logger import FIELDS
        self.assertIn(','.join(FIELDS), (ROOT/'docs/API_REFERENCE.md').read_text())
