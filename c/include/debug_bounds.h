#ifndef CIRCUIT_TO_KERNEL_DEBUG_BOUNDS_H
#define CIRCUIT_TO_KERNEL_DEBUG_BOUNDS_H

#include <stddef.h>

/* Compute the sum of count integers in O(count) time and O(1) space.
 * For count > 0, values must point to count readable integers.
 * The caller must guarantee the mathematical result fits in int;
 * the caller supplies a range whose signed sum fits the int return type.
 */
int sum_ints(const int *values, size_t count);

#endif
