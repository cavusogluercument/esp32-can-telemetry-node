# Stage 11 — Virtual CAN simulator

Synthetic deterministic signals, four standard CAN payloads per nominal second, sequence wrap, sensor/ADC/task fault injection and bus-off silence with recovery count. Raw output can be piped to the Stage 10 decoder. JSON output uses the same decoder directly. Optional real-time pacing uses a monotonic clock. No dependencies beyond Python standard library.

This is an in-process protocol simulator, not SocketCAN/vcan or a physical bus model. ADC raw values are synthetic; task fault represents a reported critical fault, not a scheduler crash. TX confirmation is unavailable; RX and TX failure counters are zero in this model. Bus-off recovery is a scripted window, not TWAI timing. Target build, hardware and external DBC checks remain pending.

Run `python -m unittest discover -s tests -v` from repository root.
