#ifndef CIRCUIT_TO_KERNEL_DYNAMIC_BUFFER_H
#define CIRCUIT_TO_KERNEL_DYNAMIC_BUFFER_H

#include <stddef.h>

/* Allocate and initialize [0, count) in O(count) time and space.
 * Return NULL for count == 0, allocation failure, or a count that cannot
 * safely be converted to the stored int values or allocated byte size.
 * The caller owns the returned allocation and must release it with free().
 */
int *range_alloc(size_t count);

#endif
