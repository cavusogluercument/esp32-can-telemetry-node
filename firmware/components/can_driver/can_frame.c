#include "can_frame.h"
bool can_frame_valid(uint32_t id, uint8_t dlc) { return id <= 0x7ffu && dlc <= 8u; }
