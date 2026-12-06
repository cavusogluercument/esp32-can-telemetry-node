#include <assert.h>
#include "system_state.h"
int main(void) {
 assert(system_state_evaluate(0,0)==SYSTEM_BOOT);
 assert(system_state_evaluate(0,1)==SYSTEM_READY);
 assert(system_state_evaluate(FAULT_CAN,1)==SYSTEM_DEGRADED);
 assert(system_state_evaluate(FAULT_SENSOR|FAULT_ADC,1)==SYSTEM_DEGRADED);
 assert(system_state_evaluate(FAULT_TASK,0)==SYSTEM_FAULT);
 assert(system_state_evaluate(FAULT_TASK|FAULT_CAN,1)==SYSTEM_FAULT);
 return 0;
}
