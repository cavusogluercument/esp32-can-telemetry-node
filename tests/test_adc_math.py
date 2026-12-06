import unittest, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ADCMathTests(unittest.TestCase):
    def test_native_adc_conversion(self):
        d=ROOT/'firmware/components/adc_driver'
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'adc_test'
            subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-I',str(d/'include'),str(d/'adc_math.c'),str(ROOT/'tests/test_adc_math.c'),'-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
