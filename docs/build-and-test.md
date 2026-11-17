Build and Verification
======================

Platform and prerequisites
--------------------------

- Linux x86-64; x86-64 System V ABI assembler (native targets)
- CMake 3.20+, GCC/Clang with C17 and C++20
- Python 3.10+ and pytest 8 or 9
- Java JDK 21 for included Java tests

Build native code
-----------------

Run from the repository root:

```bash
cmake -S . -B build/release -DCMAKE_BUILD_TYPE=Release
cmake --build build/release --parallel 2
ctest --test-dir build/release --output-on-failure
```

Debug build (separate output directory):

```bash
cmake -S . -B build/debug -DCMAKE_BUILD_TYPE=Debug
cmake --build build/debug --parallel 2
ctest --test-dir build/debug --output-on-failure
```

Build the C and C++ libraries independently of the test targets:

```bash
cmake -S . -B build/libraries -DBUILD_TESTING=OFF
cmake --build build/libraries --target ctk_c_core ctk_cpp_core
```

Python package and tests
------------------------

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest -q
```

Native and network regression checks
------------------------------------

```bash
bash tests/test_native.sh
bash tests/test_networking.sh
```

The native script places generated artifacts under `build/`. The networking script manages loopback services and cleans up launched processes after integration checks. Socket availability and local system configuration determine the networking test environment.

Optional cleanup
----------------

The build and test commands create generated files under `build/` and the Python environment under `.venv/`. To remove these generated directories after verification, first confirm they contain no other work:

```bash
rm -rf -- build .venv
```

Run this cleanup from the repository root after confirming that `build/` and `.venv/` contain only generated build and environment files.
