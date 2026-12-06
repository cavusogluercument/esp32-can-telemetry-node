"""Dependency-free checks for the repository CI contract (not a YAML parser)."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CIConfigurationTests(unittest.TestCase):
    def test_workflow_contract(self):
        workflow = (ROOT / '.github/workflows/ci.yml').read_text()
        for token in ('push:', 'pull_request:', 'workflow_dispatch:',
                      'contents: read', 'python -m unittest discover -s tests -v',
                      'shell: bash', 'idf.py set-target esp32 && idf.py build',
                      'espressif/idf:v5.4.2', 'if-no-files-found: error'):
            self.assertIn(token, workflow)
        self.assertNotIn('continue-on-error:', workflow)

    def test_firmware_build_inputs(self):
        for name in ('CMakeLists.txt', 'sdkconfig.defaults', 'main/CMakeLists.txt'):
            self.assertTrue((ROOT / 'firmware' / name).is_file(), name)
