#include "raii_resource.hpp"

#include <fstream>
#include <stdexcept>
#include <utility>

FileNote::FileNote(std::string path)
    : path_(std::move(path))
{
}

void FileNote::write(const std::string& text) const
{
    std::ofstream output(path_, std::ios::out | std::ios::trunc);
    if (!output) {
        throw std::runtime_error("unable to open output file: " + path_);
    }

    output << text;
    if (!output) {
        throw std::runtime_error("failed while writing output file: " + path_);
    }
}
