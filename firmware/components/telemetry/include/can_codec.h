#pragma once
#include <stdint.h>
#include <stdbool.h>
void encode_env(uint8_t b[8], bool valid, double t, double h, double p, uint8_t seq);
void encode_adc(uint8_t b[8], bool valid, uint16_t raw, uint16_t mv, uint8_t sensor, uint8_t can, uint8_t faults, uint8_t seq);
void encode_heartbeat(uint8_t b[8], uint32_t ms, uint8_t major, uint8_t minor, uint8_t state, uint8_t seq);
void encode_diag(uint8_t b[8], uint16_t tx, uint16_t fail, uint16_t rx, uint8_t busoff, uint8_t seq);
