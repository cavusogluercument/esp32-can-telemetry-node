import unittest, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class CodecTests(unittest.TestCase):
    def test_native_codec(self):
        d=ROOT/'firmware/components/telemetry'
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'codec_test'
            subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-I',str(d/'include'),str(d/'can_codec.c'),str(ROOT/'tests/test_can_codec.c'),'-lm','-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
