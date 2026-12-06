#include "esp_log.h"
#include "esp_timer.h"
#include "sample_store.h"
#include "can_codec.h"
#include "project_config.h"
static uint64_t now_ms(void) { return (uint64_t)esp_timer_get_time()/1000; }
#include "system_manager.h"
#include "can_driver.h"
#include "bme280.h"
#include "adc_driver.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
static void can_service(void *arg) {
    (void)arg;
    for (;;) {
        esp_err_t e = can_driver_poll();
        if (e != ESP_OK) ESP_LOGW("can", "Poll: %s", esp_err_to_name(e));
        twai_message_t m;
        for (unsigned i = 0; i < 16 && can_driver_receive(&m) == ESP_OK; ++i) { /* Drain until telemetry consumer is added. */ }
        vTaskDelay(pdMS_TO_TICKS(20));
    }
}
static void sensor_service(void *arg) {
    (void)arg;
    bool initialized=false;
    TickType_t wake = xTaskGetTickCount();
    for (;;) {
        esp_err_t e=initialized?ESP_OK:bme280_init();
        bme_sample_t sample;
        if(e==ESP_OK)e=bme280_read(&sample);
        initialized=(e==ESP_OK);
        sample_store_env(initialized ? &sample : NULL, now_ms());
        system_manager_set_fault(FAULT_SENSOR,!initialized);
        if(initialized) ESP_LOGI("sensor", "T=%.2f C RH=%.2f %% P=%.2f Pa",sample.temperature_c,sample.humidity_pct,sample.pressure_pa);
        else ESP_LOGW("sensor","%s",esp_err_to_name(e));
        vTaskDelayUntil(&wake, pdMS_TO_TICKS(APP_PERIOD_MS));
    }
}
static void adc_service(void *arg) {
    (void)arg;
    TickType_t wake = xTaskGetTickCount();
    for (;;) {
        esp_err_t e=adc_driver_init();
        adc_sample_t sample;
        if(e==ESP_OK) e=adc_driver_read(&sample);
        sample_store_adc(e == ESP_OK ? &sample : NULL, now_ms());
        system_manager_set_fault(FAULT_ADC,e!=ESP_OK);
        if(e==ESP_OK) ESP_LOGI("adc","raw=%u input=%u mV",(unsigned)sample.raw,(unsigned)sample.input_mv);
        else ESP_LOGW("adc","%s",esp_err_to_name(e));
        vTaskDelayUntil(&wake, pdMS_TO_TICKS(APP_PERIOD_MS));
    }
}
static void telemetry_service(void *arg) {
    (void)arg;
    TickType_t wake = xTaskGetTickCount();
    uint8_t seq=0;
    for (;;) {
        telemetry_snapshot_t s = sample_store_snapshot(now_ms());
        uint8_t b[8];
        system_snapshot_t sys=system_manager_snapshot();
        twai_status_info_t status;
        bool running=can_driver_status(&status)==ESP_OK && status.state==TWAI_STATE_RUNNING;
        if(running){
            encode_env(b,s.env_valid,s.env.temperature_c,s.env.humidity_pct,s.env.pressure_pa,seq);
            if(can_driver_send(APP_CAN_ENV_ID,b,8)!=ESP_OK) ESP_LOGW("telemetry","ENV queue rejected");
            encode_adc(b,s.adc_valid,s.adc.raw,s.adc.input_mv,s.env_valid?1:0,(sys.faults&FAULT_CAN)?0:1,(uint8_t)sys.faults,seq);
            if(can_driver_send(APP_CAN_ADC_ID,b,8)!=ESP_OK) ESP_LOGW("telemetry","ADC queue rejected");
            encode_heartbeat(b,(uint32_t)now_ms(),2,0,(uint8_t)sys.state,seq);
            if(can_driver_send(APP_CAN_HEARTBEAT_ID,b,8)!=ESP_OK) ESP_LOGW("telemetry","Heartbeat queue rejected");
            diag_counts_t d = can_driver_diagnostics();
            encode_diag(b,0xffff,diag_wire16(status.tx_failed_count),diag_wire16(d.rx),diag_wire8(d.busoff),seq);
            ESP_LOGI("diag", "queue rejected=%lu bus errors=%lu rx missed=%lu", (unsigned long)d.rejected, (unsigned long)status.bus_error_count, (unsigned long)status.rx_missed_count);
            if(can_driver_send(APP_CAN_DIAG_ID,b,8)!=ESP_OK) ESP_LOGW("telemetry","Diagnostics queue rejected");
        }
        ++seq;
        vTaskDelayUntil(&wake, pdMS_TO_TICKS(APP_PERIOD_MS));
    }
}
void app_main(void) {
    esp_err_t e = system_manager_start();
    if (e != ESP_OK) { ESP_LOGE("bootstrap", "Supervisor: %s", esp_err_to_name(e)); return; }
    if(xTaskCreate(sensor_service,"sensor",4096,NULL,3,NULL)!=pdPASS) system_manager_set_fault(FAULT_TASK | FAULT_SENSOR,true);
    if(xTaskCreate(adc_service,"adc",3072,NULL,3,NULL)!=pdPASS) system_manager_set_fault(FAULT_TASK | FAULT_ADC,true);
    e = can_driver_start();
    if (e != ESP_OK) { ESP_LOGE("bootstrap", "CAN: %s", esp_err_to_name(e)); return; }
    if(xTaskCreate(telemetry_service,"telemetry",3072,NULL,2,NULL)!=pdPASS) system_manager_set_fault(FAULT_TASK,true);
    if (xTaskCreate(can_service, "can_service", 3072, NULL, 4, NULL) != pdPASS) {
        system_manager_set_fault(FAULT_TASK | FAULT_CAN, true);
    }
}
