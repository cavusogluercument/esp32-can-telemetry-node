#include "system_state.h"
system_state_t system_state_evaluate(uint32_t faults, uint8_t initialized)
{
    if (faults & FAULT_TASK) return SYSTEM_FAULT;
    if (!initialized) return SYSTEM_BOOT;
    return faults ? SYSTEM_DEGRADED : SYSTEM_READY;
}
