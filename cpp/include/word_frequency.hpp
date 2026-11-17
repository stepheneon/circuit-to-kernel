#ifndef CIRCUIT_TO_KERNEL_WORD_FREQUENCY_HPP
#define CIRCUIT_TO_KERNEL_WORD_FREQUENCY_HPP

#include <cstddef>
#include <string>
#include <unordered_map>
#include <vector>

// Count tokens in expected O(n) hash-table operations plus string hashing.
// Dynamic allocation may throw std::bad_alloc. Callers synchronize any
// concurrent mutation of the input vector while it is being traversed.
std::unordered_map<std::string, std::size_t>
frequencies(const std::vector<std::string>& words);

#endif
