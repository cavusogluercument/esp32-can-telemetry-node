#pragma once
#include <stdint.h>
#include "esp_err.h"
typedef struct { uint16_t raw; uint16_t input_mv; } adc_sample_t;
esp_err_t adc_driver_init(void);
esp_err_t adc_driver_read(adc_sample_t *out);
