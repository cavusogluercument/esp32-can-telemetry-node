import unittest
import threading
import json
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from software.dashboard import snapshot
from software.dashboard.__main__ import Handler

class DashboardTests(unittest.TestCase):
    def test_normal(self):
        s = snapshot(0)
        self.assertEqual(s['state'], 'READY')
        self.assertEqual(len(s['messages']), 4)
        self.assertEqual(s['messages'][0]['temperature_c'], 25)
    def test_faults(self):
        self.assertIsNone(snapshot(1,'sensor_fault')['messages'][0]['temperature_c'])
        self.assertIsNone(snapshot(1,'adc_fault')['messages'][1]['voltage_mv'])
        self.assertEqual(snapshot(1,'task_fault')['state'], 'FAULT')
    def test_bus_off(self):
        self.assertEqual(snapshot(2,'bus_off')['messages'], [])
        self.assertEqual(snapshot(2,'bus_off')['state'], 'NO DATA')
        self.assertEqual(snapshot(3)['state'], 'READY')
    def test_http(self):
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
            base=f'http://127.0.0.1:{server.server_port}'
            try:
                with urlopen(base+'/') as r: self.assertIn(b'ESP32 CAN Telemetry Node',r.read())
                with urlopen(base+'/api/sample?cycle=2&scenario=bus_off') as r: self.assertEqual(json.load(r)['state'],'NO DATA')
                with self.assertRaises(HTTPError) as cm: urlopen(base+'/api/sample?cycle=-1')
                self.assertEqual(cm.exception.code,400)
            finally: server.shutdown();t.join()
