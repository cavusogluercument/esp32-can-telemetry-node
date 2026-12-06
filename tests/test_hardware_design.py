import csv, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class HardwareDesign(unittest.TestCase):
    def test_connectivity(self):
        with (ROOT/'hardware/connections.csv').open() as f: rows=list(csv.DictReader(f))
        pins=[r['pin'] for r in rows]; self.assertEqual(len(pins),len(set(pins)))
        n={r['pin']:r['net'] for r in rows}
        for a,b in [('U1.29','U2.1'),('U1.26','U2.4'),('U1.33','U3.3'),('U1.36','U3.4'),('U1.6','R5.2'),('U3.5','U3.7')]: self.assertEqual(n[a],n[b])
        self.assertEqual(n['U3.5'],'GND'); self.assertEqual(n['U3.2'],'3V3')
    def test_adc_margin(self):
        self.assertAlmostEqual(12000*10/57,2105.263,places=3)
        self.assertLess(12000*10.1/(46.53+10.1),2500)
