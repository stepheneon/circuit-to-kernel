#include "swap_pointers.h"

#include <stddef.h>

void swap(int *first, int *second)
{
    if (first == NULL || second == NULL || first == second) {
        return;
    }

    int temporary = *first;
    *first = *second;
    *second = temporary;
}
