#include "diag_counts.h"
void diag_increment(uint32_t *v) { if (*v < UINT32_MAX) ++*v; }
void diag_bus_state(diag_counts_t *d, bool busoff) {
    if (busoff && !d->was_busoff) diag_increment(&d->busoff);
    d->was_busoff = busoff;
}
uint16_t diag_wire16(uint32_t v) { return v >= 65535u ? 65534u : (uint16_t)v; }
uint8_t diag_wire8(uint32_t v) { return v >= 255u ? 254u : (uint8_t)v; }
