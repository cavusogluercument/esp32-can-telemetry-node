import argparse
import json
import time
from . import frames, SCENARIOS
from software.can_decoder.decoder import decode


def main():
    p = argparse.ArgumentParser(description='Generate synthetic CAN telemetry')
    p.add_argument('--cycles', type=int, default=10)
    p.add_argument('--scenario', choices=SCENARIOS, default='normal')
    p.add_argument('--fault-start', type=int, default=0)
    p.add_argument('--fault-length', type=int, default=None)
    p.add_argument('--format', choices=('raw','json'), default='raw')
    p.add_argument('--realtime', action='store_true')
    a = p.parse_args()
    if a.cycles < 1 or a.fault_start < 0 or (a.fault_length is not None and a.fault_length < 0):
        p.error('Invalid cycle count or fault window')
    start = time.monotonic()
    busoffs = 0
    previous = False
    for i in range(a.cycles):
        active = i >= a.fault_start and (a.fault_length is None or i < a.fault_start+a.fault_length)
        scenario = a.scenario if active else 'normal'
        off = scenario == 'bus_off'
        if off and not previous:
            busoffs = min(254, busoffs+1)
        previous = off
        if a.realtime:
            time.sleep(max(0, start+i-time.monotonic()))
        for f in frames(i, scenario, busoffs):
            data = f.data
            print(f'{f.frame_id:03X}#{data.hex().upper()}' if a.format == 'raw' else json.dumps(decode(f.frame_id,data)), flush=True)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
