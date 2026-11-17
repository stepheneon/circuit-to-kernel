#include "strict_int_parser.hpp"

#include <charconv>
#include <stdexcept>
#include <system_error>

int parse_int_strict(const std::string& text)
{
    if (text.empty()) {
        throw std::invalid_argument("integer text must not be empty");
    }

    const char* first = text.data();
    const char* last = first + text.size();
    bool explicit_plus = (*first == '+');
    if (explicit_plus) {
        ++first;
        if (first == last) {
            throw std::invalid_argument("sign must be followed by digits");
        }
    }

    int value = 0;
    const auto result = std::from_chars(first, last, value);
    if (result.ec == std::errc::result_out_of_range) {
        throw std::out_of_range("integer value is outside the int range");
    }
    if (result.ec != std::errc{} || result.ptr != last) {
        throw std::invalid_argument("text is not a strictly formatted integer");
    }
    return value;
}
