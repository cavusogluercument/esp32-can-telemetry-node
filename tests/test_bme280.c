#include "bme280_math.h"
#include <assert.h>
#include <math.h>
int main(void){
 bme_cal_t c={.t1=27504,.t2=26435,.t3=-1000,.p1=36477,.p2=-10685,.p3=3024,.p4=2855,.p5=140,.p6=-7,.p7=15500,.p8=-14600,.p9=6000,.h2=362,.h4=325,.h5=50,.h6=30,.h1=75}; bme_sample_t s;
 assert(bme_compensate(&c,519888,415148,30000,&s));assert(fabs(s.temperature_c-25.08)<0.02);assert(fabs(s.pressure_pa-100653.27)<1);assert(s.humidity_pct>=0&&s.humidity_pct<=100);
 assert(!bme_compensate(&c,0x80000,415148,30000,&s));c.p1=0;assert(!bme_compensate(&c,519888,415148,30000,&s));
 uint8_t a[26]={0},h[7]={0};h[3]=0xff;h[4]=0xff;h[5]=0x80;bme_parse(&c,a,h);assert(c.h4==-1&&c.h5==-2033);return 0;
}
