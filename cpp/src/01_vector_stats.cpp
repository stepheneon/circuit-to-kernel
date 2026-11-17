#include "vector_stats.hpp"

#include <numeric>
#include <stdexcept>

double mean(const std::vector<int>& values)
{
    if (values.empty()) {
        throw std::invalid_argument("mean requires at least one value");
    }

    const long double total = std::accumulate(
        values.begin(), values.end(), 0.0L
    );
    return static_cast<double>(total / static_cast<long double>(values.size()));
}
