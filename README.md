# ESP32 CAN Telemetry Node V2

![Project overview](assets/social-preview.png)

![ESP32](https://img.shields.io/badge/Target-ESP32-2563eb) ![ESP-IDF](https://img.shields.io/badge/ESP--IDF-5.4.2-2563eb) ![Python](https://img.shields.io/badge/Host-Python-3776ab) ![CAN](https://img.shields.io/badge/Classical_CAN-500_kbit%2Fs-0891b2)

A modular embedded telemetry prototype combining ESP32 firmware, Classical CAN communication and a hardware-free Python telemetry pipeline.

**Development status:** Host- and target-build-tested release candidate. GitHub remote CI passed on Python 3.9 and 3.12, including an ESP-IDF 5.4.2 firmware build. Physical hardware validation is pending. Not automotive-qualified.

## Architecture

```mermaid
flowchart LR
  B[BME280] --> E[ESP32 / FreeRTOS]
  A[Analog input] --> E
  E --> C[TWAI / CAN transceiver]
  S[Python simulator] --> D[CAN decoder]
  D --> W[Local dashboard]
  D --> L[CSV logger]
```

The host pipeline currently consumes simulated frames, not a live CAN adapter.

## Features

- ESP-IDF firmware with sensor, ADC, telemetry and CAN service tasks.
- Four standard 8-byte CAN messages, documented scaling and DBC definition.
- Synthetic normal and fault scenarios, Python decoder, local dashboard and CSV export.
- Native C and Python integration tests; configured GitHub Actions workflow.
- Electronic connectivity and PCB placement studies (not fabrication-ready).

## Quick start

From the repository root, use Python 3.9 or later. Host tests require GCC on Linux or WSL.

```sh
python -m software.can_decoder 100#FF9C1388018BCD01
python -m software.can_simulator --cycles 10 --format json
python -m software.dashboard
```

Open http://127.0.0.1:8765 for simulated telemetry. In another terminal, export a session to a new file:

```sh
python -m software.data_logger session.csv --cycles 60 --scenario bus_off --fault-start 20 --fault-length 5
python -m unittest discover -s tests -v
```

## CAN interface

| ID | Payload | Nominal period |
|---|---|---|
| 0x100 | Environment | 1000 ms |
| 0x101 | Analog and faults | 1000 ms |
| 0x110 | Heartbeat | 1000 ms |
| 0x120 | Diagnostics | 1000 ms |

See the [protocol specification](protocol/CAN_PROTOCOL.md) and [DBC](protocol/telemetry.dbc).

## Repository map

| Directory | Purpose |
|---|---|
| `firmware/` | ESP-IDF components and application |
| `software/` | Decoder, simulator, dashboard and logger |
| `protocol/` | CAN specification and DBC |
| `hardware/` | Schematic connectivity and PCB placement studies |
| `tests/` | Host unit and integration tests |
| `docs/` | Engineering documentation and validation reports |

## Verification and limitations

The host suite checks portable C algorithms, Python tools and cross-language frame encoding. GitHub Actions completed successfully: 45/45 tests on each of Python 3.9 and 3.12, plus a successful ESP-IDF 5.4.2 firmware build. A local ESP-IDF target build, independent DBC round-trip test and browser CSV session were validated. No physical CAN, target timing or native KiCad ERC/DRC is claimed. CLI, CSV and browser sessions track simulated bus-off transitions; the stateless API accepts an explicit count.

## Documentation

[Technical documentation index](docs/INDEX.md) · [Firmware setup](firmware/README.md) · [User guide](docs/USER_GUIDE.md) · [Validation status](docs/VALIDATION_STATUS.md) · [Release validation report](docs/VALIDATION_REPORT.md) · [Hardware design](hardware/README.md) · [PCB study](hardware/pcb/README.md)

## Release candidate

Version `2.0.0-rc.1` is a host- and target-build-tested prototype candidate, not a production release. See [changelog](CHANGELOG.md) and [release guide](docs/RELEASE_GUIDE.md).
