import unittest, subprocess, tempfile
from pathlib import Path
class BmeTests(unittest.TestCase):
    def test_native_compensation(self):
        root=Path(__file__).resolve().parents[1]
        b=root/'firmware/components/bme280'
        with tempfile.TemporaryDirectory() as d:
            exe=Path(d)/'test'
            subprocess.run(['cc','-std=c99','-Wall','-Wextra','-Werror','-I',str(b/'include'),str(b/'bme280_math.c'),str(root/'tests/test_bme280.c'),'-lm','-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
