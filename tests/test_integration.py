import csv
import ctypes as C
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from software.can_simulator import frames, SCENARIOS
from software.can_decoder.decoder import decode, parse_line
from software.dashboard import snapshot
from software.data_logger import export

ROOT = Path(__file__).resolve().parents[1]

class IntegrationTests(unittest.TestCase):
    def test_pipeline_all_scenarios(self):
        for scenario in SCENARIOS:
            for cycle in (0, 1, 255, 256, 4294968):
                with self.subTest(scenario=scenario, cycle=cycle):
                    fs = frames(cycle, scenario)
                    s = snapshot(cycle, scenario)
                    self.assertEqual(len(fs), 0 if scenario == 'bus_off' else 4)
                    self.assertEqual(s['messages'], [dict(parse_line(f.line()), frame=f.line()) for f in fs])
                    self.assertEqual(s['state'], {'normal':'READY','sensor_fault':'DEGRADED','adc_fault':'DEGRADED','task_fault':'FAULT','bus_off':'NO DATA'}[scenario])
                    for m in s['messages']:
                        self.assertEqual(m['counter'], cycle % 256)
                    if fs:
                        self.assertEqual(s['messages'][2]['uptime_ms'], cycle*1000 % 2**32)

    def test_csv_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            for scenario in SCENARIOS:
                path = Path(tmp)/f'{scenario}.csv'
                sid = export(path, 8, scenario, 2, 3)
                with path.open(newline='') as f:
                    records = list(csv.DictReader(f))
                self.assertEqual(len(records), 8)
                for i, row in enumerate(records):
                    active = scenario if 2 <= i < 5 else 'normal'
                    s = snapshot(i, active, int(scenario == 'bus_off' and i >= 2))
                    self.assertEqual(row['session_id'], sid)
                    self.assertEqual(row['state'], s['state'])
                    self.assertEqual(int(row['frame_count']), len(s['messages']))
                    self.assertEqual(int(row['elapsed_ms']), i*1000)
                    for m in s['messages']:
                        self.assertEqual(row[m['kind']+'_frame'], m['frame'])
                        for k,v in m.items():
                            if k in row:
                                self.assertEqual(row[k], '' if v is None else str(v))
                    if not s['messages']:
                        self.assertTrue(all(row[k]=='' for k in ('temperature_c','voltage_mv','environment_frame','heartbeat_frame','faults')))

    def test_cli_pipeline(self):
        raw = subprocess.check_output([sys.executable,'-m','software.can_simulator','--cycles','8','--scenario','bus_off','--fault-start','2','--fault-length','3'], cwd=ROOT)
        decoded = subprocess.check_output([sys.executable,'-m','software.can_decoder'], input=raw,cwd=ROOT)
        expected = [parse_line(f.line()) for i in range(8) if not 2<=i<5 for f in frames(i)]
        for m in expected:
            if m["kind"] == "diagnostics" and m["counter"] >= 5:
                m["bus_off_count"] = 1
        self.assertEqual([json.loads(line) for line in decoded.splitlines()], expected)

    def test_c_encoder_python_decoder(self):
        d = ROOT/'firmware/components/telemetry'
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)/'codec.so'
            subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-shared','-fPIC','-I',str(d/'include'),str(d/'can_codec.c'),'-lm','-o',str(lib)],check=True)
            codec = C.CDLL(str(lib))
            buf = (C.c_uint8*8)()
            signatures = {'encode_env':[C.c_bool,C.c_double,C.c_double,C.c_double,C.c_uint8], 'encode_adc':[C.c_bool,C.c_uint16,C.c_uint16,C.c_uint8,C.c_uint8,C.c_uint8,C.c_uint8], 'encode_heartbeat':[C.c_uint32]+[C.c_uint8]*4,'encode_diag':[C.c_uint16]*3+[C.c_uint8]*2}
            for name, types in signatures.items():
                fn=getattr(codec,name); fn.argtypes=[C.POINTER(C.c_uint8)]+types; fn.restype=None
            for cycle in range(300):
                for scenario in ('normal','sensor_fault','adc_fault','task_fault'):
                    for f in frames(cycle,scenario):
                        m=decode(f.frame_id,f.data); seq=m['counter']
                        if f.frame_id==0x100:
                            codec.encode_env(buf,m['valid'],m['temperature_c'] or 0,m['humidity_pct'] or 0,m['pressure_pa'] or 0,seq)
                        elif f.frame_id==0x101:
                            codec.encode_adc(buf,m['valid'],m['raw'] or 0,m['voltage_mv'] or 0,m['sensor_valid'],m['can_healthy'],m['faults'],seq)
                        elif f.frame_id==0x110:
                            codec.encode_heartbeat(buf,m['uptime_ms'],m['major'],m['minor'],f.data[6],seq)
                        else:
                            codec.encode_diag(buf,65535,m['tx_failed'],m['rx_count'],m['bus_off_count'],seq)
                        self.assertEqual(bytes(buf),f.data,(cycle,scenario,f.frame_id))
