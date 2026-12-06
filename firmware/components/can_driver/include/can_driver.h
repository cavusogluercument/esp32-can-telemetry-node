#pragma once
#include "esp_err.h"
#include "driver/twai.h"
#include "can_frame.h"
/* Single owner must call start and poll; transmit may be called by tasks. */
esp_err_t can_driver_start(void);
esp_err_t can_driver_send(uint32_t id, const uint8_t *data, uint8_t dlc);
esp_err_t can_driver_poll(void);
esp_err_t can_driver_status(twai_status_info_t *status);
esp_err_t can_driver_receive(twai_message_t *message);

#include "diag_counts.h"
diag_counts_t can_driver_diagnostics(void);
