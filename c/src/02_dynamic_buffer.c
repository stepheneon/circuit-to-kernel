#include "dynamic_buffer.h"

#include <limits.h>
#include <stdint.h>
#include <stdlib.h>

int *range_alloc(size_t count)
{
    if (count == 0 || count > SIZE_MAX / sizeof(int) ||
        count > (size_t)INT_MAX + 1U) {
        return NULL;
    }

    int *values = malloc(count * sizeof(*values));
    if (values == NULL) {
        return NULL;
    }

    for (size_t index = 0; index < count; ++index) {
        values[index] = (int)index;
    }

    return values;
}
