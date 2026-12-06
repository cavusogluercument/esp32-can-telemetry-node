#pragma once
#include <stdint.h>
typedef enum { SYSTEM_BOOT=0, SYSTEM_READY, SYSTEM_DEGRADED, SYSTEM_FAULT } system_state_t;
enum { FAULT_CAN=1u, FAULT_SENSOR=2u, FAULT_ADC=4u, FAULT_TASK=8u };
system_state_t system_state_evaluate(uint32_t faults, uint8_t initialized);
