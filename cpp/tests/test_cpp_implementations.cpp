#ifdef NDEBUG
#undef NDEBUG
#endif

#include "raii_resource.hpp"
#include "vector_stats.hpp"

#include <cassert>
#include <chrono>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <stdexcept>
#include <string>

static void test_mean()
{
    assert(std::abs(mean({1, 2, 3, 4}) - 2.5) < 1e-9);
    assert(mean({-2, 0, 2}) == 0.0);
    assert(mean({42}) == 42.0);

    bool caught = false;
    try {
        (void)mean({});
    } catch (const std::invalid_argument&) {
        caught = true;
    }
    assert(caught);
}

static void test_file_resource()
{
    const auto unique_suffix =
        std::chrono::steady_clock::now().time_since_epoch().count();
    const auto path = std::filesystem::temp_directory_path() /
        ("circuit_to_kernel_cpp_note_" + std::to_string(unique_suffix) + ".txt");
    FileNote note(path.string());
    note.write("hello");

    {
        std::ifstream input(path);
        std::string contents;
        input >> contents;
        assert(contents == "hello");
    }

    note.write("updated");
    {
        std::ifstream input(path);
        std::string contents;
        input >> contents;
        assert(contents == "updated");
    }

    std::filesystem::remove(path);

    bool caught = false;
    try {
        FileNote invalid("/not/a/real/circuit_to_kernel_dir/note.txt");
        invalid.write("x");
    } catch (const std::runtime_error&) {
        caught = true;
    }
    assert(caught);
}

int main()
{
    test_mean();
    test_file_resource();
    return 0;
}
