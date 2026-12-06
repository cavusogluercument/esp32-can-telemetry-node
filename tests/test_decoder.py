import unittest
from software.can_decoder.decoder import parse_line

class DecoderTests(unittest.TestCase):
    def test_environment(self):
        d = parse_line('(1.23) can0 100#FF9C1388018BCD01')
        self.assertEqual((d['temperature_c'],d['humidity_pct'],d['pressure_pa']),(-1,50,101325))
    def test_invalid(self):
        self.assertIsNone(parse_line('100#8000FFFFFFFFFF00')['temperature_c'])
        self.assertFalse(parse_line('101#FFFFFFFF01000000')['valid'])
    def test_analog(self):
        d = parse_line('101#0FFF2EE0010100FF')
        self.assertEqual((d['raw'],d['voltage_mv'],d['counter']),(4095,12000,255))
    def test_heartbeat(self):
        d = parse_line('110#FFFFFFFF02000300')
        self.assertEqual((d['uptime_ms'],d['state']),(4294967295,'FAULT'))
    def test_diagnostics(self):
        d = parse_line('120#FFFF0001FFFEFE00')
        self.assertEqual((d['confirmed_tx'],d['tx_failed'],d['rx_count'],d['bus_off_count']),(None,1,65534,254))
    def test_reject(self):
        for line in ['100#00','100#R','100##0000000000000000','00000100#0000000000000000','123#0000000000000000']:
            with self.subTest(line=line), self.assertRaises(ValueError):
                parse_line(line)
