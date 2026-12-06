#include "can_codec.h"
#include <assert.h>
#include <string.h>
#include <math.h>
int main(void){uint8_t b[8];
 encode_env(b,true,-12.34,50,100000,255);assert(!memcmp(b,(uint8_t[]){0xfb,0x2e,0x13,0x88,1,0x86,0xa0,255},8));
 encode_env(b,true,NAN,50,100000,0);assert(!memcmp(b,(uint8_t[]){0x80,0,255,255,255,255,255,0},8));
 encode_adc(b,true,4095,12000,1,1,0,3);assert(!memcmp(b,(uint8_t[]){15,255,46,224,1,1,0,3},8));
 encode_adc(b,true,4096,0,0,0,4,0);assert(b[0]==255&&b[3]==255);
 encode_heartbeat(b,0x12345678,2,0,1,4);assert(!memcmp(b,(uint8_t[]){0x12,0x34,0x56,0x78,2,0,1,4},8));
 encode_diag(b,65535,2,65535,255,5);assert(!memcmp(b,(uint8_t[]){255,255,0,2,255,255,255,5},8));return 0;}
