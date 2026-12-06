import unittest, subprocess, tempfile, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class StateTests(unittest.TestCase):
    def test_native_state_logic(self):
        cc = shutil.which('gcc') or shutil.which('clang')
        if not cc: self.skipTest('Native C compiler unavailable')
        component = ROOT/'firmware/components/system_manager'
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp)/'state_test.exe'
            subprocess.run([cc,'-std=c11','-Wall','-Wextra','-Werror','-I',str(component/'include'),str(component/'system_state.c'),str(ROOT/'tests/test_system_state.c'),'-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
