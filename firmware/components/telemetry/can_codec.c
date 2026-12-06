#include "can_codec.h"
#include <math.h>
static void u16(uint8_t *b,uint16_t v){b[0]=v>>8;b[1]=v;}
static void u24(uint8_t *b,uint32_t v){b[0]=v>>16;b[1]=v>>8;b[2]=v;}
void encode_env(uint8_t b[8],bool valid,double t,double h,double p,uint8_t seq){
 valid=valid && isfinite(t)&&isfinite(h)&&isfinite(p)&&t>=-40&&t<=85&&h>=0&&h<=100&&p>=30000&&p<=110000;
 u16(b,valid?(uint16_t)(int16_t)lround(t*100):0x8000);
 u16(b+2,valid?(uint16_t)lround(h*100):0xffff);
 u24(b+4,valid?(uint32_t)lround(p):0xffffff);b[7]=seq;
}
void encode_adc(uint8_t b[8],bool valid,uint16_t raw,uint16_t mv,uint8_t sensor,uint8_t can,uint8_t faults,uint8_t seq){
 valid=valid&&raw<=4095&&mv<=12000;u16(b,valid?raw:0xffff);u16(b+2,valid?mv:0xffff);b[4]=sensor;b[5]=can;b[6]=faults;b[7]=seq;
}
void encode_heartbeat(uint8_t b[8],uint32_t ms,uint8_t major,uint8_t minor,uint8_t state,uint8_t seq){b[0]=ms>>24;u24(b+1,ms);b[4]=major;b[5]=minor;b[6]=state;b[7]=seq;}
void encode_diag(uint8_t b[8],uint16_t tx,uint16_t fail,uint16_t rx,uint8_t busoff,uint8_t seq){u16(b,tx);u16(b+2,fail);u16(b+4,rx);b[6]=busoff;b[7]=seq;}
