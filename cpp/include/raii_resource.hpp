#ifndef CIRCUIT_TO_KERNEL_RAII_RESOURCE_HPP
#define CIRCUIT_TO_KERNEL_RAII_RESOURCE_HPP

#include <string>

// FileNote writes a complete text record to a path supplied by the caller.
// std::ofstream owns and closes its file descriptor via RAII, even if a
// write throws. O(text.size()) I/O; open/write failures throw runtime_error.
// Callers coordinate concurrent writes that target the same path.
class FileNote {
public:
    explicit FileNote(std::string path);
    void write(const std::string& text) const;

private:
    std::string path_;
};

#endif
