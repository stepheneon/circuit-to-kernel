#ifndef CIRCUIT_TO_KERNEL_HEAP_COPY_H
#define CIRCUIT_TO_KERNEL_HEAP_COPY_H

#include <stddef.h>

/* Copy count integers into newly allocated storage in O(count) time/space.
 * Return NULL for count == 0, invalid source pointer, size overflow,
 * or allocation failure. On success, the caller must free() the result.
 * For count > 0, source must point to count readable integers.
 */
int *heap_copy(const int *source, size_t count);

#endif
