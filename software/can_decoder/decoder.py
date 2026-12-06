"""Decode the V2 standard CAN protocol without third-party dependencies."""
import re


def decode(frame_id: int, data: bytes) -> dict:
    if len(data) != 8 or frame_id not in (0x100, 0x101, 0x110, 0x120):
        raise ValueError('Expected a known standard ID and exactly eight bytes')
    def u(start, end):
        return int.from_bytes(data[start:end], 'big')
    def bounded(value, low, high):
        return value if low <= value <= high else None
    result = {'id': f'0x{frame_id:03X}', 'counter': data[7]}
    if frame_id == 0x100:
        t = bounded(int.from_bytes(data[:2], 'big', signed=True), -4000, 8500)
        h = bounded(u(2, 4), 0, 10000)
        p = bounded(u(4, 7), 30000, 110000)
        valid = all(x is not None for x in (t, h, p))
        result.update(kind='environment', valid=valid, temperature_c=t/100 if valid else None,
                      humidity_pct=h/100 if valid else None, pressure_pa=p if valid else None)
    elif frame_id == 0x101:
        raw, mv = bounded(u(0, 2), 0, 4095), bounded(u(2, 4), 0, 12000)
        valid = raw is not None and mv is not None
        result.update(kind='analog', valid=valid, raw=raw if valid else None,
                      voltage_mv=mv if valid else None, sensor_valid=bounded(data[4], 0, 1),
                      can_healthy=bounded(data[5], 0, 1), faults=data[6])
    elif frame_id == 0x110:
        result.update(kind='heartbeat', uptime_ms=u(0, 4), major=data[4], minor=data[5],
                      state={0:'BOOT',1:'READY',2:'DEGRADED',3:'FAULT'}.get(data[6]))
    else:
        result.update(kind='diagnostics', confirmed_tx=bounded(u(0,2),0,65534),
                      tx_failed=bounded(u(2,4),0,65534), rx_count=bounded(u(4,6),0,65534),
                      bus_off_count=bounded(data[6],0,254))
    return result


def parse_line(line: str) -> dict:
    """Accept ID#DATA or compact candump lines with optional timestamp/interface."""
    match = re.fullmatch(r'(?:\(\d+(?:\.\d+)?\)\s+)?(?:[\w.-]+\s+)?([0-9a-fA-F]{3})#([0-9a-fA-F]{16})', line.strip())
    if not match:
        raise ValueError('Expected standard ID#16 hex digits (no RTR or FD)')
    return decode(int(match[1],16), bytes.fromhex(match[2]))
