# Firmware implementation

The ESP32 application starts the system manager, sensor and ADC tasks, then the CAN driver and telemetry/CAN service tasks. If CAN startup fails, app_main returns; automatic initial-start retry is not implemented.

| Task | Priority | Stack (bytes) | Nominal cadence |
|---|---:|---:|---|
| sensor | 3 | 4096 | 1000 ms |
| adc | 3 | 3072 | 1000 ms |
| telemetry | 2 | 3072 | 1000 ms |
| can_service | 4 | 3072 | 20 ms delay after polling |

Sensor and ADC tasks update the synchronized sample store and fault flags. Samples expire after 2500 ms. The telemetry task takes a snapshot, encodes four standard eight-byte frames when TWAI reports running, and increments the sequence even when transmission is skipped. Queue acceptance does not prove bus delivery. The CAN service polls recovery state and drains up to 16 receive frames per iteration.

BME280 uses I2C at address 0x76; ADC1 channel 6 measures the divided analog input. See [hardware notes](../hardware/README.md) for pin assignments and restrictions. The wire contract is [CAN protocol](../protocol/CAN_PROTOCOL.md). Confirmed transmission count is unavailable and encoded as 0xffff. Fault bits represent CAN, sensor, ADC and task faults.

Task timing, stack sizing, ADC accuracy and recovery behavior require target validation. Host tests exercise portable algorithms, not FreeRTOS execution.
