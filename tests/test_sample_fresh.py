import unittest, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class FreshnessTests(unittest.TestCase):
    def test_native_freshness(self):
        d=ROOT/'firmware/components/telemetry'
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'fresh_test'
            subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-I',str(d/'include'),str(d/'sample_fresh.c'),str(ROOT/'tests/test_sample_fresh.c'),'-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
