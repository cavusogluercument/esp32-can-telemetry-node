# Stage 10 validation

Host tests cover all four message IDs, invalid sentinels, signed temperature,
maximum ADC and uptime, and malformed/unsupported frames. See test output.
The decoder follows the Stage 09 DBC and protocol manually; cantools is not
installed, so independent DBC parser comparison is pending. Live CAN reception,
ESP-IDF target build and physical hardware verification remain pending.
