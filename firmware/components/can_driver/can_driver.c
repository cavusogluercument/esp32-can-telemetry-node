#include "can_driver.h"
#include "project_config.h"
#include "system_manager.h"
#include "freertos/FreeRTOS.h"
#include <string.h>
static bool installed;
static portMUX_TYPE diag_lock = portMUX_INITIALIZER_UNLOCKED;
static diag_counts_t counts;
diag_counts_t can_driver_diagnostics(void) {
    portENTER_CRITICAL(&diag_lock);
    diag_counts_t copy = counts;
    portEXIT_CRITICAL(&diag_lock);
    return copy;
}
esp_err_t can_driver_start(void) {
    if (installed) return ESP_ERR_INVALID_STATE;
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(APP_CAN_TX_GPIO, APP_CAN_RX_GPIO, TWAI_MODE_NORMAL);
    g.tx_queue_len = 8; g.rx_queue_len = 16;
    g.alerts_enabled = TWAI_ALERT_BUS_OFF | TWAI_ALERT_BUS_RECOVERED | TWAI_ALERT_ERR_PASS | TWAI_ALERT_TX_FAILED;
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    esp_err_t e = twai_driver_install(&g, &t, &f);
    if (e != ESP_OK) return e;
    installed = true;
    e = twai_start();
    if (e != ESP_OK) { if (twai_driver_uninstall() == ESP_OK) installed = false; }
    system_manager_set_fault(FAULT_CAN, e != ESP_OK);
    return e;
}
esp_err_t can_driver_send(uint32_t id, const uint8_t *data, uint8_t dlc) {
    if (!can_frame_valid(id, dlc) || (dlc && !data)) return ESP_ERR_INVALID_ARG;
    twai_message_t m = {0}; m.identifier = id; m.data_length_code = dlc;
    if (dlc) memcpy(m.data, data, dlc);
    esp_err_t e = twai_transmit(&m, 0);
    if (e != ESP_OK) {
        portENTER_CRITICAL(&diag_lock);
        diag_increment(&counts.rejected);
        portEXIT_CRITICAL(&diag_lock);
    }
    return e;
}
esp_err_t can_driver_receive(twai_message_t *message) {
    if (!message) return ESP_ERR_INVALID_ARG;
    esp_err_t e = twai_receive(message, 0);
    if (e == ESP_OK) {
        portENTER_CRITICAL(&diag_lock);
        diag_increment(&counts.rx);
        portEXIT_CRITICAL(&diag_lock);
    }
    return e;
}
esp_err_t can_driver_status(twai_status_info_t *status) {
    if (!status) return ESP_ERR_INVALID_ARG;
    return twai_get_status_info(status);
}
esp_err_t can_driver_poll(void) {
    uint32_t alerts = 0;
    esp_err_t e = twai_read_alerts(&alerts, 0);
    if (e != ESP_OK && e != ESP_ERR_TIMEOUT) goto fault;
    twai_status_info_t s;
    e = twai_get_status_info(&s);
    if (e != ESP_OK) goto fault;
    portENTER_CRITICAL(&diag_lock);
    diag_bus_state(&counts, s.state == TWAI_STATE_BUS_OFF);
    portEXIT_CRITICAL(&diag_lock);
    if (s.state == TWAI_STATE_BUS_OFF) {
        system_manager_set_fault(FAULT_CAN, true);
        return twai_initiate_recovery();
    }
    if (s.state == TWAI_STATE_STOPPED) {
        e = twai_start();
        if (e != ESP_OK) goto fault;
        return ESP_OK; /* Recheck health on next poll. */
    }
    system_manager_set_fault(FAULT_CAN, s.state != TWAI_STATE_RUNNING || s.tx_error_counter >= 128 || s.rx_error_counter >= 128);
    return ESP_OK;
fault:
    system_manager_set_fault(FAULT_CAN, true);
    return e;
}
