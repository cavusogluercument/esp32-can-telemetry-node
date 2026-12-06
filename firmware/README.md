# Firmware setup

Use ESP-IDF v5.4.2 (locally build-verified). Open an ESP-IDF terminal, then run:

```sh
cd firmware
idf.py set-target esp32
idf.py build
```

The application implements sensor, ADC, CAN and telemetry tasks. See [firmware design](../docs/FIRMWARE_DESIGN.md). Target execution remains unverified.
