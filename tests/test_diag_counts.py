import unittest, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class DiagnosticsTests(unittest.TestCase):
    def test_native_diagnostics(self):
        d=ROOT/'firmware/components/can_driver'
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'diag_test'
            subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-I',str(d/'include'),str(d/'diag_counts.c'),str(ROOT/'tests/test_diag_counts.c'),'-lm','-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
