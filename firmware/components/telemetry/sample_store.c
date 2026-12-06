#include "sample_store.h"
#include "freertos/FreeRTOS.h"
static portMUX_TYPE lock = portMUX_INITIALIZER_UNLOCKED;
static telemetry_snapshot_t store;
void sample_store_env(const bme_sample_t *sample, uint64_t now) {
    portENTER_CRITICAL(&lock);
    store.env_valid = sample != NULL;
    if (sample) { store.env = *sample; store.env_ms = now; }
    portEXIT_CRITICAL(&lock);
}
void sample_store_adc(const adc_sample_t *sample, uint64_t now) {
    portENTER_CRITICAL(&lock);
    store.adc_valid = sample != NULL;
    if (sample) { store.adc = *sample; store.adc_ms = now; }
    portEXIT_CRITICAL(&lock);
}
telemetry_snapshot_t sample_store_snapshot(uint64_t now) {
    portENTER_CRITICAL(&lock);
    telemetry_snapshot_t s = store;
    portEXIT_CRITICAL(&lock);
    s.env_valid = sample_fresh(s.env_valid, now, s.env_ms, 2500);
    s.adc_valid = sample_fresh(s.adc_valid, now, s.adc_ms, 2500);
    return s;
}
