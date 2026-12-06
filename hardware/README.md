# Preliminary electronic schematic

Bench-only design, not fabrication-ready. See `schematic.svg` (connectivity drawing), `schematic.dot` (editable source), `connections.csv` (pin-level net list), and `bom.csv` (candidate parts). This is not a native KiCad schematic.

- Use an externally regulated, current-limited 3.3 V supply rated at least 500 mA; verify voltage at the module under load. No 12 V supply input. F1 is a candidate requiring voltage-drop and trip-current review.
- ESP32-WROOM-32E: GPIO5 TX, GPIO4 RX, GPIO21 SDA, GPIO22 SCL, GPIO34 ADC1_CH6. GPIO5 is a strapping pin; verify transceiver loading at boot. EN and GPIO0 have 10k pull-ups; manual reset/boot switches. UART header uses 3.3 V logic only; do not backfeed power.
- SN65HVD230: D=1, GND=2, VCC=3, R=4, Vref=5 (unconnected), CANL=6, CANH=7, RS=8 (ground for high speed). Optional 120 ohm termination enabled only at a bus end; two end terminators total. CAN TVS candidate requires footprint and clamping review.
- BME280 bare sensor: CSB high, SDO low (0x76), external 4.7k I2C pull-ups; both supply pins bypassed. Keep sensor away from heat sources.
- ADC: 47k/10k divider, 100nF filter, nominal gain 5.7; 12 V gives 2.105 V at ADC. Thevenin resistance 8.25k, time constant 0.825 ms. With 1% resistors, worst-case divider output at 12 V is approximately 2.14 V. Clamp candidate is not a validated overvoltage solution: rail injection, leakage, power-off behavior and fault energy must be reviewed. Never apply voltage while board is unpowered; use current-limited 0–12 V bench source and common ground.
- Verify all pin numbers against exact manufacturer datasheets, module land pattern, supply transient response, ADC settling/calibration and protection parts before PCB fabrication. No ERC or physical testing performed.
