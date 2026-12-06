# Release validation report

Candidate: `2.0.0-rc.1`

## Local validation evidence

User-supplied terminal logs show ESP-IDF 5.4.2 target compilation, project version 2.0.0-rc.1, 45 passing regression tests and 4,800 passing DBC raw round-trip frames (cantools 45.3.1). DBC physical scaling was inspected at cycle 100, not exhaustively tested.

- Target: ESP32; application binary: 223120 bytes; reported image size: 223008 bytes.
- SHA-256 of the user-built binary: `2b6464f854278605c25ca45456a3b398c58115a01818401c0b5cdfe6c56c3228`. Binary itself was not supplied or independently hashed.
- Browser screenshot: READY at cycle 321 with bus-off count 1.
- Exported CSV independently compared against simulator snapshots: 300 cycles, 1000 frames; scenario counts: {'normal': 83, 'sensor_fault': 59, 'adc_fault': 64, 'bus_off': 50, 'task_fault': 44}.

## Packaging

The candidate incorporates the three locally applied firmware fixes (TWAI dependency, BME280 conditional formatting, explicit project version). Original repository license text is preserved verbatim; review its abbreviated wording before publication. No generated firmware binaries or raw terminal logs are included. Rebuild the packaged source before publication.

## Outstanding

Remote CI, physical hardware, HIL, runtime memory/timing, live CAN integration and native KiCad ERC/DRC. Not fabrication-ready or automotive-qualified.
