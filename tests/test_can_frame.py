import unittest, tempfile, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class CanFrameTests(unittest.TestCase):
    def test_native_frame_validation(self):
        c = ROOT / 'firmware/components/can_driver'
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/'test.c'
            f.write_text('#include <assert.h>\n#include "can_frame.h"\nint main(void){assert(can_frame_valid(0,0));assert(can_frame_valid(0x7ff,8));assert(!can_frame_valid(0x800,8));assert(!can_frame_valid(0x100,9));return 0;}')
            exe = Path(d)/'test'
            subprocess.run(['cc','-Wall','-Wextra','-Werror','-I',str(c/'include'),str(c/'can_frame.c'),str(f),'-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
