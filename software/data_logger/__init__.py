"""Persistent simulation session exports, one row per cycle."""
import csv
from pathlib import Path
from uuid import uuid4
from software.dashboard import snapshot
from software.can_simulator import SCENARIOS

FIELDS = ('session_id','source','cycle','elapsed_ms','scenario','state','frame_count',
          'temperature_c','humidity_pct','pressure_pa','voltage_mv','raw','faults',
          'confirmed_tx','tx_failed','rx_count','bus_off_count','environment_frame',
          'analog_frame','heartbeat_frame','diagnostics_frame')

def rows(cycles, scenario='normal', fault_start=0, fault_length=None, session_id=None):
    if not 1 <= cycles <= 100000 or scenario not in SCENARIOS or fault_start < 0 or (fault_length is not None and fault_length < 0):
        raise ValueError('Invalid session parameters')
    sid = session_id or uuid4().hex
    for cycle in range(cycles):
        active = scenario if cycle >= fault_start and (fault_length is None or cycle < fault_start + fault_length) else 'normal'
        s = snapshot(cycle, active, int(scenario == 'bus_off' and fault_length != 0 and cycle >= fault_start))
        row = dict(session_id=sid, source='simulation', cycle=cycle, elapsed_ms=cycle*1000,
                   scenario=active, state=s['state'], frame_count=len(s['messages']))
        for m in s['messages']:
            row[m['kind']+'_frame'] = m['frame']
            row.update({k:v for k,v in m.items() if k in FIELDS})
        yield row

def export(path, cycles, scenario='normal', fault_start=0, fault_length=None):
    iterator = rows(cycles, scenario, fault_start, fault_length)
    first = next(iterator)  # validate before creating file
    with Path(path).open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader(); writer.writerow(first); writer.writerows(iterator)
    return first['session_id']
