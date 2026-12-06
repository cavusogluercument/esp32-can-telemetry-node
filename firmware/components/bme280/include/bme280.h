#pragma once
#include "esp_err.h"
#include "bme280_math.h"
/* Single-owner API; call from one task only. */
esp_err_t bme280_init(void);
esp_err_t bme280_read(bme_sample_t *out);
