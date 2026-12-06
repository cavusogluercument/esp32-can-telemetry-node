#pragma once
#include <stdint.h>
#include <stdbool.h>
typedef struct { uint16_t t1,p1; int16_t t2,t3,p2,p3,p4,p5,p6,p7,p8,p9; uint8_t h1,h3; int16_t h2,h4,h5; int8_t h6; } bme_cal_t;
typedef struct { double temperature_c, pressure_pa, humidity_pct; } bme_sample_t;
void bme_parse(bme_cal_t *c,const uint8_t a[26],const uint8_t h[7]);
bool bme_compensate(const bme_cal_t *c,uint32_t t,uint32_t p,uint16_t h,bme_sample_t *out);
