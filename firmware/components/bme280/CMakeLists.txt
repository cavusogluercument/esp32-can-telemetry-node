idf_component_register(SRCS "bme280.c" "bme280_math.c" INCLUDE_DIRS "include" REQUIRES esp_driver_i2c project_config freertos)
