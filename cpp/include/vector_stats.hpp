#ifndef CIRCUIT_TO_KERNEL_VECTOR_STATS_HPP
#define CIRCUIT_TO_KERNEL_VECTOR_STATS_HPP

#include <vector>

// Compute the arithmetic mean in O(n) time and O(1) extra space.
// Empty input throws std::invalid_argument. Accumulation uses long double
// to reduce intermediate integer-overflow risk; final result is double.
double mean(const std::vector<int>& values);

#endif
