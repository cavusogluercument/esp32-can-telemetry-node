#include <stddef.h>
#include "adc_driver.h"
#include "adc_math.h"
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
static adc_oneshot_unit_handle_t unit;
static adc_cali_handle_t calibration;
esp_err_t adc_driver_init(void) {
    if (calibration) return ESP_OK;
    adc_oneshot_unit_init_cfg_t u = {.unit_id=ADC_UNIT_1};
    esp_err_t e = adc_oneshot_new_unit(&u,&unit);
    if (e != ESP_OK) return e;
    adc_oneshot_chan_cfg_t c = {.atten=ADC_ATTEN_DB_12,.bitwidth=ADC_BITWIDTH_12};
    e = adc_oneshot_config_channel(unit,ADC_CHANNEL_6,&c);
    if (e == ESP_OK) {
        adc_cali_line_fitting_config_t cfg = {.unit_id=ADC_UNIT_1,.atten=ADC_ATTEN_DB_12,.bitwidth=ADC_BITWIDTH_12,.default_vref=0};
        e = adc_cali_create_scheme_line_fitting(&cfg,&calibration);
    }
    if (e != ESP_OK) { adc_oneshot_del_unit(unit); unit=NULL; calibration=NULL; }
    return e;
}
esp_err_t adc_driver_read(adc_sample_t *out) {
    if (!out) return ESP_ERR_INVALID_ARG;
    if (!calibration) return ESP_ERR_INVALID_STATE;
    int raw_sum=0, mv_sum=0;
    for (int i=0;i<16;i++) {
        int raw,mv;
        esp_err_t e=adc_oneshot_read(unit,ADC_CHANNEL_6,&raw);
        if(e!=ESP_OK) return e;
        e=adc_cali_raw_to_voltage(calibration,raw,&mv);
        if(e!=ESP_OK) return e;
        raw_sum+=raw; mv_sum+=mv;
    }
    uint16_t input;
    if(!adc_input_mv((mv_sum+8)/16,&input)) return ESP_ERR_INVALID_RESPONSE;
    *out=(adc_sample_t){.raw=(uint16_t)((raw_sum+8)/16),.input_mv=input};
    return ESP_OK;
}
