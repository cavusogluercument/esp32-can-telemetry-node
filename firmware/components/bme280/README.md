# BME280 driver
I2C port 0, 100 kHz, address 0x76, external pull-ups required. Forced mode, x1 oversampling for all channels. Single task owns the driver. Compensation is independent of ESP-IDF. Samples are logged, not yet transmitted over CAN.
