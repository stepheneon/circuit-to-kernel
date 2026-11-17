#include "word_frequency.hpp"

std::unordered_map<std::string, std::size_t>
frequencies(const std::vector<std::string>& words)
{
    std::unordered_map<std::string, std::size_t> counts;
    for (const std::string& word : words) {
        ++counts[word];
    }
    return counts;
}
