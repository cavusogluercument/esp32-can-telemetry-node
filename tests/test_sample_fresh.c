#include "sample_fresh.h"
#include <assert.h>
int main(void) {
 assert(!sample_fresh(false,0,0,2500));
 assert(sample_fresh(true,0,0,2500));
 assert(sample_fresh(true,3500,1000,2500));
 assert(!sample_fresh(true,3501,1000,2500));
 assert(!sample_fresh(true,999,1000,2500));
 return 0;
}
