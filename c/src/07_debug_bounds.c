#include "debug_bounds.h"

int sum_ints(const int *values, size_t count)
{
    int total = 0;

    for (size_t index = 0; index < count; ++index) {
        total += values[index];
    }

    return total;
}
