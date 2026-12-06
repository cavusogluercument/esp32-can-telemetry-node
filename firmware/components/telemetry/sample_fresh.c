#include "sample_fresh.h"
bool sample_fresh(bool valid, uint64_t now, uint64_t stamp, uint64_t max_age) {
    return valid && now >= stamp && now - stamp <= max_age;
}
