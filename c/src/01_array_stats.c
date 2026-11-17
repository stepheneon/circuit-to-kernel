#include "array_stats.h"

#include <limits.h>

int min_value(const int *values, size_t count)
{
    int minimum = INT_MAX;

    for (size_t index = 0; index < count; ++index) {
        if (values[index] < minimum) {
            minimum = values[index];
        }
    }

    return minimum;
}

int max_value(const int *values, size_t count)
{
    int maximum = INT_MIN;

    for (size_t index = 0; index < count; ++index) {
        if (values[index] > maximum) {
            maximum = values[index];
        }
    }

    return maximum;
}
