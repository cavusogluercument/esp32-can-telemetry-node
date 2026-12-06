#include "diag_counts.h"
#include <assert.h>
int main(void) {
    diag_counts_t d = {0};
    diag_bus_state(&d,true); diag_bus_state(&d,true); assert(d.busoff==1);
    diag_bus_state(&d,false); diag_bus_state(&d,true); assert(d.busoff==2);
    diag_increment(&d.rx); assert(d.rx==1);
    d.rx=UINT32_MAX; diag_increment(&d.rx); assert(d.rx==UINT32_MAX);
    assert(diag_wire16(65535)==65534 && diag_wire16(42)==42);
    assert(diag_wire8(255)==254 && diag_wire8(42)==42);
    return 0;
}
