#include "bme280_math.h"
#include <math.h>
static uint16_t u16(const uint8_t *p){return (uint16_t)(p[0]|(p[1]<<8));}
static int16_t s12(unsigned x){return (int16_t)(x>=2048 ? (int)x-4096 : (int)x);}
void bme_parse(bme_cal_t *c,const uint8_t a[26],const uint8_t h[7]){
*c=(bme_cal_t){.t1=u16(a),.t2=(int16_t)u16(a+2),.t3=(int16_t)u16(a+4),.p1=u16(a+6),.p2=(int16_t)u16(a+8),.p3=(int16_t)u16(a+10),.p4=(int16_t)u16(a+12),.p5=(int16_t)u16(a+14),.p6=(int16_t)u16(a+16),.p7=(int16_t)u16(a+18),.p8=(int16_t)u16(a+20),.p9=(int16_t)u16(a+22),.h1=a[25],.h2=(int16_t)u16(h),.h3=h[2],.h4=s12((h[3]<<4)|(h[4]&15)),.h5=s12((h[5]<<4)|(h[4]>>4)),.h6=(int8_t)h[6]};
}
bool bme_compensate(const bme_cal_t *c,uint32_t t,uint32_t p,uint16_t h,bme_sample_t *out){
if(!c||!out||!c->p1||!c->t1||t>=1048576||p>=1048576||t==0x80000||p==0x80000||h==0x8000)return false;
double v1=(t/16384.0-c->t1/1024.0)*c->t2;
double v2=t/131072.0-c->t1/8192.0; v2=v2*v2*c->t3;
double fine=v1+v2, temp=fine/5120.0;
v1=fine/2.0-64000.0; v2=v1*v1*c->p6/32768.0; v2+=v1*c->p5*2.0; v2=v2/4.0+c->p4*65536.0;
v1=(c->p3*v1*v1/524288.0+c->p2*v1)/524288.0; v1=(1.0+v1/32768.0)*c->p1;
if(fabs(v1)<1e-9)return false;
double pressure=(1048576.0-p-v2/4096.0)*6250.0/v1;
pressure+=(c->p9*pressure*pressure/2147483648.0+c->p8*pressure/32768.0+c->p7)/16.0;
double hum=fine-76800.0; hum=(h-(c->h4*64.0+c->h5/16384.0*hum))*(c->h2/65536.0*(1.0+c->h6/67108864.0*hum*(1.0+c->h3/67108864.0*hum))); hum*=1.0-c->h1*hum/524288.0;
if(!isfinite(temp)||!isfinite(pressure)||!isfinite(hum)||temp< -40||temp>85||pressure<30000||pressure>110000)return false;
*out=(bme_sample_t){temp,pressure,fmax(0,fmin(100,hum))};return true;
}
