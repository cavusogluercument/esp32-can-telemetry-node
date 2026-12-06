#include "adc_math.h"
bool adc_input_mv(int pin_mv, uint16_t *out) {
    /* 47k upper, 10k lower: nominal gain 5.7. */
    if (!out || pin_mv < 0 || pin_mv > 2500) return false;
    int mv = (pin_mv * 57 + 5) / 10;
    if (mv > 12000) return false;
    *out = (uint16_t)mv;
    return true;
}
