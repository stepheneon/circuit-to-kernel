#ifdef NDEBUG
#undef NDEBUG
#endif

#include "array_stats.h"
#include "dynamic_buffer.h"

#include <assert.h>
#include <limits.h>
#include <stddef.h>
#include <stdlib.h>

int main(void)
{
    const int values[] = {4, -1, 7, 3};
    assert(min_value(values, 4) == -1);
    assert(max_value(values, 4) == 7);

    const int extremes[] = {INT_MAX, 0, INT_MIN};
    assert(min_value(extremes, 3) == INT_MIN);
    assert(max_value(extremes, 3) == INT_MAX);

    const int singleton[] = {42};
    assert(min_value(singleton, 1) == 42);
    assert(max_value(singleton, 1) == 42);

    int *allocated = range_alloc(5);
    assert(allocated != NULL);
    for (size_t index = 0; index < 5; ++index) {
        assert(allocated[index] == (int)index);
    }

    allocated[2] = -7;
    assert(allocated[2] == -7);
    assert(allocated[3] == 3);
    free(allocated);

    assert(range_alloc(0) == NULL);
    return 0;
}
