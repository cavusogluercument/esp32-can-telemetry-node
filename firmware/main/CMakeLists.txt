idf_component_register(SRCS "main.c" INCLUDE_DIRS "." REQUIRES system_manager can_driver bme280 adc_driver log freertos telemetry esp_timer project_config)
