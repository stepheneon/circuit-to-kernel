#ifndef CIRCUIT_TO_KERNEL_ARRAY_STATS_H
#define CIRCUIT_TO_KERNEL_ARRAY_STATS_H

#include <stddef.h>

/* Compute the minimum or maximum of count integers in O(count) time.
 * For count == 0, return INT_MAX or INT_MIN respectively.
 * For count > 0, values must address at least count readable integers.
 * Neither function allocates memory or performs synchronization.
 */
int min_value(const int *values, size_t count);
int max_value(const int *values, size_t count);

#endif
