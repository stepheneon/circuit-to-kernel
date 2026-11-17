#include "heap_copy.h"

#include <stdint.h>
#include <stdlib.h>
#include <string.h>

int *heap_copy(const int *source, size_t count)
{
    if (count == 0 || source == NULL || count > SIZE_MAX / sizeof(int)) {
        return NULL;
    }

    int *copy = malloc(count * sizeof(*copy));
    if (copy == NULL) {
        return NULL;
    }

    memcpy(copy, source, count * sizeof(*copy));
    return copy;
}
