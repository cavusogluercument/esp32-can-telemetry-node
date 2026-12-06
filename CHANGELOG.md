# Changelog

## 2.0.0-rc.1

- Modular ESP-IDF firmware, CAN protocol and portable C codecs.
- Python simulator, decoder, local dashboard and CSV logging.
- Consistent simulated bus-off recovery count across CLI and CSV; browser supplies its own session count to the stateless API.
- Host tests, CI configuration, engineering documentation and presentation assets.
- Schematic connectivity and PCB placement studies only; not manufacturing files.
- ESP-IDF 5.4.2 TWAI dependency compatibility, BME280 warning fix and explicit firmware version. Local target compilation, DBC round-trip and browser CSV validation completed; remote CI passed with 90/90 test executions and a successful ESP32 firmware build; physical tests remain pending.
