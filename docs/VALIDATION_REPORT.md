# Release validation report

Candidate: `2.0.0-rc.1`

## Local validation evidence

User-supplied terminal logs show ESP-IDF 5.4.2 target compilation, project version 2.0.0-rc.1, 45 passing regression tests and 4,800 passing DBC raw round-trip frames (cantools 45.3.1). DBC physical scaling was inspected at cycle 100, not exhaustively tested.

- Target: ESP32; application binary: 223120 bytes; reported image size: 223008 bytes.
- SHA-256 of the user-built binary: `2b6464f854278605c25ca45456a3b398c58115a01818401c0b5cdfe6c56c3228`. Binary itself was not supplied or independently hashed.
- Browser screenshot: READY at cycle 321 with bus-off count 1.
- Exported CSV independently compared against simulator snapshots: 300 cycles, 1000 frames; scenario counts: {'normal': 83, 'sensor_fault': 59, 'adc_fault': 64, 'bus_off': 50, 'task_fault': 44}.

## Packaging

The candidate incorporates the three locally applied firmware fixes (TWAI dependency, BME280 conditional formatting, explicit project version). The complete MIT license is included, preserving the original copyright holder and year. No generated firmware binaries or raw terminal logs are included. Rebuild the packaged source before publication.

## Remote CI evidence

- Source commit: `1bd76f0`.
- Workflow: Continuous Integration #1.
- Branch: `feature/v2-release`.
- Overall result: SUCCESS.
- Total workflow duration: 2 minutes 29 seconds.
- Python 3.9: 45/45 tests passed in 2.725 seconds.
- Python 3.12: 45/45 tests passed in 1.071 seconds.
- Total test executions: 90/90 passed.
- ESP-IDF 5.4.2: 1014/1014 build steps completed.
- Target: ESP32.
- Firmware version: 2.0.0-rc.1.
- Application binary: 223120 bytes.
- Application partition: 1048576 bytes.
- Four CI artifact archives passed ZIP integrity checks.
- Application binary SHA-256:
  `23b8f18ae3a522d8afa61b3b20dc55f0d087b2e98524c0198b2c7a0e8bd3cbd4`.
- Firmware metadata and SHA-256 were independently inspected from the supplied CI artifact.
- Bit-for-bit reproducible builds and physical hardware operation have not been established.

## Outstanding

Physical hardware, HIL, runtime memory/timing, live CAN integration and native KiCad ERC/DRC. Not fabrication-ready or automotive-qualified.
