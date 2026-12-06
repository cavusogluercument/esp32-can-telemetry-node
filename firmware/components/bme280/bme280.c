#include "bme280.h"
#include "project_config.h"
#include "driver/i2c_master.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
static i2c_master_bus_handle_t bus;
static i2c_master_dev_handle_t dev;
static bme_cal_t cal;
static bool ready;
static esp_err_t rd(uint8_t reg,uint8_t *buf,size_t n){return i2c_master_transmit_receive(dev,&reg,1,buf,n,100);}
static esp_err_t wr(uint8_t reg,uint8_t value){uint8_t b[]={reg,value};return i2c_master_transmit(dev,b,2,100);}
#define TRY(x) do { esp_err_t e=(x); if(e!=ESP_OK)return e; } while(0)
esp_err_t bme280_init(void){
ready=false;
if(!bus){i2c_master_bus_config_t cfg={.i2c_port=I2C_NUM_0,.sda_io_num=APP_I2C_SDA_GPIO,.scl_io_num=APP_I2C_SCL_GPIO,.clk_source=I2C_CLK_SRC_DEFAULT,.glitch_ignore_cnt=7}; TRY(i2c_new_master_bus(&cfg,&bus));}
if(!dev){i2c_device_config_t cfg={.dev_addr_length=I2C_ADDR_BIT_LEN_7,.device_address=APP_BME280_ADDRESS,.scl_speed_hz=100000};TRY(i2c_master_bus_add_device(bus,&cfg,&dev));}
uint8_t id,status,a[26],h[7];TRY(rd(0xd0,&id,1));if(id!=0x60)return ESP_ERR_NOT_SUPPORTED;
TRY(wr(0xe0,0xb6));vTaskDelay(pdMS_TO_TICKS(10));
for(unsigned i=0;i<20;i++){TRY(rd(0xf3,&status,1));if(!(status&1))break;if(i==19)return ESP_ERR_TIMEOUT;vTaskDelay(pdMS_TO_TICKS(5));}
TRY(rd(0x88,a,sizeof a));TRY(rd(0xe1,h,sizeof h));bme_parse(&cal,a,h);if(!cal.p1||!cal.t1)return ESP_ERR_INVALID_RESPONSE;
TRY(wr(0xf2,1));TRY(wr(0xf5,0));ready=true;return ESP_OK;
}
esp_err_t bme280_read(bme_sample_t *out){
if (!out) {
    return ESP_ERR_INVALID_ARG;
}

if (!ready) {
    return ESP_ERR_INVALID_STATE;
}
TRY(wr(0xf4,0x25));vTaskDelay(pdMS_TO_TICKS(15));uint8_t s,b[8];
for(unsigned i=0;i<20;i++){TRY(rd(0xf3,&s,1));if(!(s&8))break;if(i==19)return ESP_ERR_TIMEOUT;vTaskDelay(pdMS_TO_TICKS(5));}
TRY(rd(0xf7,b,8));uint32_t p=((uint32_t)b[0]<<12)|((uint32_t)b[1]<<4)|(b[2]>>4),t=((uint32_t)b[3]<<12)|((uint32_t)b[4]<<4)|(b[5]>>4);return bme_compensate(&cal,t,p,(uint16_t)(b[6]<<8|b[7]),out)?ESP_OK:ESP_ERR_INVALID_RESPONSE;
}
