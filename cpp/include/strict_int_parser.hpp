#ifndef CIRCUIT_TO_KERNEL_STRICT_INT_PARSER_HPP
#define CIRCUIT_TO_KERNEL_STRICT_INT_PARSER_HPP

#include <string>

// Parse a signed base-10 int with no leading/trailing whitespace.
// A leading + or - is accepted. Invalid input throws invalid_argument;
// out-of-range values throw out_of_range. Parsing is O(text.size()).
int parse_int_strict(const std::string& text);

#endif
