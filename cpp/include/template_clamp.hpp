#ifndef CIRCUIT_TO_KERNEL_TEMPLATE_CLAMP_HPP
#define CIRCUIT_TO_KERNEL_TEMPLATE_CLAMP_HPP

#include <stdexcept>

// Clamp an ordered value to [lower, upper] with O(1) comparisons.
// Reversed bounds throw invalid_argument. T must support a strict weak
// order; NaN inputs retain the comparison semantics of the underlying type.
template <typename T>
constexpr T clamp_value(T value, T lower, T upper)
{
    if (upper < lower) {
        throw std::invalid_argument("upper bound must not be less than lower bound");
    }
    if (value < lower) {
        return lower;
    }
    if (value > upper) {
        return upper;
    }
    return value;
}

#endif
