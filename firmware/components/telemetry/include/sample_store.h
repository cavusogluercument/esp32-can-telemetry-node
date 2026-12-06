#pragma once
#include <stdbool.h>
#include <stdint.h>
#include "bme280_math.h"
#include "adc_driver.h"
typedef struct {
    bme_sample_t env;
    adc_sample_t adc;
    uint64_t env_ms, adc_ms;
    bool env_valid, adc_valid;
} telemetry_snapshot_t;
#include "sample_fresh.h"
void sample_store_env(const bme_sample_t *sample, uint64_t now);
void sample_store_adc(const adc_sample_t *sample, uint64_t now);
telemetry_snapshot_t sample_store_snapshot(uint64_t now);
