#pragma once
#include <stdbool.h>
#include "esp_err.h"
#include "system_state.h"
typedef struct { system_state_t state; uint32_t faults; uint32_t cycles; } system_snapshot_t;
esp_err_t system_manager_start(void);
void system_manager_set_fault(uint32_t mask, bool active);
system_snapshot_t system_manager_snapshot(void);
