import unittest
import subprocess
import sys
from software.can_simulator import frames
from software.can_decoder.decoder import decode, parse_line

class SimulatorTests(unittest.TestCase):
    def test_normal(self):
        for i in range(300):
            f = frames(i)
            self.assertEqual(len(f),4)
            d = [parse_line(x.line()) for x in f]
            self.assertTrue(d[0]['valid'] and d[1]['valid'])
            self.assertEqual(d[2]['state'],'READY')
            self.assertTrue(all(x['counter']==i%256 for x in d))
    def test_faults(self):
        for scenario, index, mask in [('sensor_fault',0,2),('adc_fault',1,4)]:
            d = [decode(f.frame_id,f.data) for f in frames(0,scenario)]
            self.assertFalse(d[index]['valid'])
            self.assertEqual(d[1]['faults'],mask)
            self.assertEqual(d[2]['state'],'DEGRADED')
        self.assertEqual(parse_line(frames(0,'task_fault')[2].line())['state'],'FAULT')
    def test_busoff_recovery(self):
        self.assertEqual(frames(0,'bus_off'),())
        out = subprocess.check_output([sys.executable,'-m','software.can_simulator','--cycles','4','--scenario','bus_off','--fault-start','1','--fault-length','2'],text=True)
        d = [parse_line(x) for x in out.splitlines()]
        self.assertEqual(len(d),8)
        self.assertEqual(d[-1]['bus_off_count'],1)
        self.assertEqual(d[-1]['counter'],3)
    def test_determinism(self):
        self.assertEqual(frames(42),frames(42))
        with self.assertRaises(ValueError): frames(-1)
        with self.assertRaises(ValueError): frames(0,'unknown')
