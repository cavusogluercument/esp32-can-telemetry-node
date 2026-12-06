# Proposed CAN protocol baseline

Preserve legacy IDs and big-endian byte layout. All frames use standard identifiers and DLC 8. Nominal period: 1000 ms per ID.

| ID | Byte layout (zero-based) |
|---|---|
| 0x100 | 0–1 signed temperature x100 °C; 2–3 unsigned RH x100 %; 4–6 unsigned pressure Pa; 7 counter |
| 0x101 | 0–1 ADC raw; 2–3 input mV; 4 sensor status; 5 CAN status; 6 error flags; 7 counter |
| 0x110 | 0–3 uptime ms; 4 major; 5 minor; 6 state; 7 counter |
| 0x120 | 0–1 confirmed TX; 2–3 TX failures; 4–5 RX count; 6 bus-off count; 7 counter |

Stage 08 conventions: temperature invalid raw 0x8000, RH and ADC invalid 0xFFFF, pressure invalid 0xFFFFFF. Sensor status 1=fresh environment, 0=invalid; CAN status 1=healthy, 0=fault. Fault bits 0 CAN, 1 sensor, 2 ADC, 3 task. State 0 boot, 1 ready, 2 degraded, 3 fault. Counter is shared per cycle and wraps modulo 256, including skipped cycles. Uptime wraps modulo 2^32 ms. Diagnostic confirmed TX and RX counts use 0xFFFF (unavailable), bus-off count uses 0xFF (unavailable) until Stage 09; TX failures use driver count saturated at 65534. Queue acceptance is not TX confirmation. DBC consumers must explicitly recognize raw sentinels. Firmware version fields are 2,0.

### Stage 09 diagnostic semantics
RXCount counts frames dequeued by the application (including extended/RTR frames). BusOffCount counts observed entries into bus-off, not repeated polls. TXFailed is the TWAI driver failed-transmission counter; queue rejection is separately logged. ConfirmedTX remains 0xFFFF: coalesced alerts cannot establish exact successful transmission counts. Valid counters saturate at 65534 or 254 on the wire.
