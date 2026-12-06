#pragma once
#include <stdint.h>
#include <stdbool.h>
typedef struct { uint32_t rx, busoff, rejected; bool was_busoff; } diag_counts_t;
void diag_increment(uint32_t *v);
void diag_bus_state(diag_counts_t *d, bool busoff);
uint16_t diag_wire16(uint32_t v);
uint8_t diag_wire8(uint32_t v);
