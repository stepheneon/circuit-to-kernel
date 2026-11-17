Programming interfaces
======================

CircuitToKernel exposes algorithms and data structures through installable
Python modules and separately compiled C17 and C++20 static libraries.
The Java examples are compiled with the native test workflow; each language
retains its own interface and build requirements.

Python imports
--------------

Install from the repository root, then call functions through the existing
`algorithms` and `structures` modules:

```bash
python3 -m pip install -e ".[test]"
```

```python
from algorithms import binary_search
from structures import AVLTree

position = binary_search([2, 4, 7, 11], 7)
assert position == 2

tree = AVLTree()
for value in (7, 2, 11, 4):
    tree.insert(value)
assert tree.inorder() == [2, 4, 7, 11]
```

`binary_search` requires ascending sorted input and returns `-1` when the
target is absent. The tree exposes insertion and ordered traversal; see
[Algorithms](algorithms.md) and [Data structures](data-structures.md) for
complexity and exception behavior. API contracts are also present in the
Python function Docstrings.

C17 interface
-------------

The public function declarations and ownership contracts live in `c/include/`.
CMake builds `ctk_c_core`, and `c/tests/` supplies invocation examples.

```c
#include "array_stats.h"
#include "swap_pointers.h"

int main(void) {
    int values[] = {2, 4, 7};
    int first = 3;
    int second = 9;

    int minimum = min_value(values, 3);
    swap(&first, &second);
    return (minimum == 2 && first == 9 && second == 3) ? 0 : 1;
}
```

To compile a saved `example.c` against the library after building with CMake:

```bash
cc -std=c17 -I c/include example.c build/release/libctk_c_core.a -o example
./example
```

Callers are responsible for satisfying the buffer-length contracts stated
in the headers. Functions returning allocated buffers, such as `heap_copy`
and `range_alloc`, transfer ownership to the caller, which must call `free()`.

C++20 interface
---------------

CMake builds the `ctk_cpp_core` static library. The declarations under
`cpp/include/` specify preconditions, exceptions and resource lifetimes.

```cpp
#include "vector_stats.hpp"
#include <vector>

int main() {
    const double result = mean(std::vector<int>{2, 4, 6});
    return result == 4.0 ? 0 : 1;
}
```

To compile a saved `example.cpp` against the C++ library:

```bash
c++ -std=c++20 -I cpp/include example.cpp build/release/libctk_cpp_core.a -o example
./example
```

Public C++ interfaces include the strict integer parser, the RAII-backed
file writer, an owned binary tree and validated scalar balance operations.
See [Native interfaces](native-interfaces.md) for contract details.

Build and verification
----------------------

Build the native libraries and run their existing behavior tests with:

```bash
cmake -S . -B build/release -DCMAKE_BUILD_TYPE=Release
cmake --build build/release
ctest --test-dir build/release --output-on-failure
```

See [Build and test](build-and-test.md) for Java, networking and system-level
checks. The library targets and public headers are useful for inspecting and
reproducing implementations; they are not a promise of a stable external SDK.
