#pragma once
#include <stdbool.h>
#include <stdint.h>
bool sample_fresh(bool valid, uint64_t now, uint64_t stamp, uint64_t max_age);
