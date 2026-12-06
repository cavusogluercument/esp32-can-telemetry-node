"""Local simulated telemetry dashboard."""
from software.can_simulator import frames, SCENARIOS
from software.can_decoder.decoder import decode


def snapshot(cycle, scenario='normal', bus_off_count=0):
    messages = [{**decode(f.frame_id, f.data), 'frame': f.line()} for f in frames(cycle, scenario, bus_off_count)]
    return {'cycle': cycle, 'scenario': scenario, 'messages': messages,
            'state': next((m['state'] for m in messages if m['kind']=='heartbeat'), 'NO DATA')}
