#include <assert.h>
#include "adc_math.h"
int main(void) {
    uint16_t v;
    assert(adc_input_mv(0,&v)&&v==0);
    assert(adc_input_mv(1000,&v)&&v==5700);
    assert(adc_input_mv(2105,&v)&&v==11999);
    assert(!adc_input_mv(2106,&v));
    assert(!adc_input_mv(-1,&v));
    assert(!adc_input_mv(2501,&v));
    assert(!adc_input_mv(1000,0));
    return 0;
}
