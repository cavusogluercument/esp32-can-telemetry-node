#include "system_manager.h"
#include "project_config.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_log.h"
static portMUX_TYPE lock = portMUX_INITIALIZER_UNLOCKED;
static uint32_t faults, cycles;
static bool initialized, started;
void system_manager_set_fault(uint32_t mask, bool active)
{
    portENTER_CRITICAL(&lock);
    if (active) faults |= mask; else faults &= ~mask;
    portEXIT_CRITICAL(&lock);
}
system_snapshot_t system_manager_snapshot(void)
{
    portENTER_CRITICAL(&lock);
    system_snapshot_t s = {system_state_evaluate(faults, initialized), faults, cycles};
    portEXIT_CRITICAL(&lock);
    return s;
}
static void supervisor(void *arg)
{
    (void)arg;
    TickType_t wake = xTaskGetTickCount();
    for (;;) {
        portENTER_CRITICAL(&lock);
        ++cycles;
        portEXIT_CRITICAL(&lock);
        system_snapshot_t s = system_manager_snapshot();
        ESP_LOGI("supervisor", "state=%d faults=0x%lx cycle=%lu", (int)s.state, (unsigned long)s.faults, (unsigned long)s.cycles);
        vTaskDelayUntil(&wake, pdMS_TO_TICKS(APP_PERIOD_MS));
    }
}
esp_err_t system_manager_start(void)
{
    portENTER_CRITICAL(&lock);
    if (started) { portEXIT_CRITICAL(&lock); return ESP_ERR_INVALID_STATE; }
    started = true;
    /* Drivers are absent: do not advertise a healthy hardware system. */
    faults = FAULT_CAN | FAULT_SENSOR | FAULT_ADC;
    initialized = true;
    portEXIT_CRITICAL(&lock);
    if (xTaskCreate(supervisor, "supervisor", 3072, NULL, 3, NULL) != pdPASS) {
        system_manager_set_fault(FAULT_TASK, true);
        return ESP_ERR_NO_MEM;
    }
    return ESP_OK;
}
