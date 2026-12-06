# System requirements

All requirements are proposed targets, not verified capabilities.

| ID | Requirement | Acceptance criterion |
|---|---|---|
| SYS-01 | ESP32 target with ESP-IDF 5.x and FreeRTOS | Clean target build |
| CAN-01 | Classical CAN, standard 11-bit IDs, 500 kbit/s | Analyzer confirms bitrate and IDs |
| CAN-02 | Four periodic eight-byte telemetry frames | Each ID observed once per nominal 1000 ms cycle under unloaded bus conditions |
| CAN-03 | Recover from bus-off without reboot | Controlled bench fault and successful recovery |
| ENV-01 | BME280 over I2C | Compensated temperature, humidity and pressure compared with reference |
| ADC-01 | Nominal 0–12 V measurement | Calibrated bench sweep; target error <= 2% of full scale |
| ERR-01 | Sensor faults must not terminate telemetry | Disconnect sensor; heartbeat continues and fault is flagged |
| SW-01 | Host decoder rejects malformed frames | Automated negative tests |
| SW-02 | Simulator and CSV logging | Decode and log deterministic simulated frames |
| SW-03 | Desktop dashboard | Display live and simulated measurements with stale-data indication |
| HW-01 | Prototype schematic and PCB | ERC/DRC review and bench bring-up before fabrication readiness claim |

## Baseline decisions
ESP32 classic, SN65HVD230 at 3.3 V, GPIO5 TX, GPIO4 RX, GPIO21 SDA, GPIO22 SCL, BME280 address 0x76. ADC pin and calibration strategy require board confirmation. Retain the legacy 100k/27k divider as a design candidate, not a validated input circuit. Digital input and dashboard are future scope.

Not automotive-qualified or safety-critical. Do not connect to a live vehicle network during development. Use an isolated bench CAN network and current-limited supply.
