"""Deterministic, in-process CAN telemetry simulator."""
import math
from dataclasses import dataclass

SCENARIOS = ('normal', 'sensor_fault', 'adc_fault', 'bus_off', 'task_fault')

@dataclass(frozen=True)
class Frame:
    frame_id: int
    data: bytes

    def line(self):
        return f'{self.frame_id:03X}#{self.data.hex().upper()}'


def frames(cycle: int, scenario: str = 'normal', bus_off_count: int = 0):
    """Generate one nominal 1-second cycle; bus-off suppresses all frames."""
    if cycle < 0 or scenario not in SCENARIOS or not 0 <= bus_off_count <= 254:
        raise ValueError('Invalid cycle or scenario')
    seq = cycle % 256
    if scenario == 'bus_off':
        return ()
    fault = {'sensor_fault': 2, 'adc_fault': 4, 'task_fault': 8}.get(scenario, 0)
    t = round(2500 + 500 * math.sin(cycle / 10))
    h = round(5000 + 1000 * math.cos(cycle / 10))
    p = round(101325 + 500 * math.sin(cycle / 20))
    mv = round(6000 + 3000 * math.sin(cycle / 15))
    raw = round(mv / 12000 * 4095)  # synthetic, not calibrated ADC physics
    def u(v, n):
        return v.to_bytes(n, 'big')
    env = bytes.fromhex('8000FFFFFFFFFF') if fault == 2 else u(t,2)+u(h,2)+u(p,3)
    adc = b'\xff'*4 if fault == 4 else u(raw,2)+u(mv,2)
    state = 3 if fault == 8 else 2 if fault else 1
    return (Frame(0x100, env+bytes([seq])),
            Frame(0x101, adc+bytes([int(fault != 2),1,fault,seq])),
            Frame(0x110, u((cycle*1000)%2**32,4)+bytes([2,0,state,seq])),
            Frame(0x120, b'\xff\xff'+bytes(4)+bytes([bus_off_count, seq])))
