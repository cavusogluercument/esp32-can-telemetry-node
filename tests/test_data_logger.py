import csv
import tempfile
import unittest
from pathlib import Path
from software.data_logger import rows, export

class LoggerTests(unittest.TestCase):
    def test_normal(self):
        r=list(rows(2,session_id='test'))
        self.assertEqual(r[0]['temperature_c'],25)
        self.assertEqual(r[0]['raw'],2048)
        self.assertTrue(r[0]['analog_frame'].startswith('101#'))
        self.assertEqual(r[1]['elapsed_ms'],1000)
        self.assertEqual(r[1]['session_id'],'test')
    def test_bus_off(self):
        r=list(rows(4,'bus_off',1,2))
        self.assertEqual([x['frame_count'] for x in r],[4,0,0,4])
        self.assertNotIn('temperature_c',r[1])
    def test_sensor_fault(self):
        self.assertIsNone(next(rows(1,'sensor_fault'))['temperature_c'])
        self.assertIsNone(next(rows(1,'adc_fault'))['voltage_mv'])
    def test_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'session.csv'; sid=export(p,3,'bus_off',1,1)
            with p.open(newline='') as f: r=list(csv.DictReader(f))
            self.assertEqual(len(r),3); self.assertEqual(r[1]['temperature_c'],'')
            self.assertEqual(r[0]['session_id'],sid)
            with self.assertRaises(FileExistsError): export(p,1)
    def test_invalid(self):
        with self.assertRaises(ValueError): list(rows(0))
