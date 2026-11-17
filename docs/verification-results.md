Verification Results
====================

Environment and date
--------------------

The checks below were rerun against this release source tree on 2026-11-17 in a Linux x86-64 container.

- GCC / G++ 14.2.0
- CMake 3.31.6
- Python 3.13.5
- pytest 9.0.2
- OpenJDK 21.0.12
- Ninja 1.12.1

Executed checks
---------------

Full Python test suite

- Result: 204 passed
- Scope: Algorithms, data structures, implementation contracts, edge cases, smoke tests, and networking reliability

CMake Release build and CTest

- Result: 7/7 passed
- Scope: C, C++, x86-64 assembly, and Java behavior tests

CMake Debug build and CTest

- Result: 7/7 passed
- Scope: Same native and Java test targets in Debug configuration

Python compile check

- Result: PASS
- Scope: `compileall` across source, tests, networking, systems, and discrete-mathematics modules

Native and network shell syntax

- Result: PASS
- Scope: 8 shell scripts parsed with `bash -n`

Standalone loopback networking integration

- Result: PASS
- Scope: TCP, UDP, HTTP, framing, and latency checks

GitHub Actions

- Result: Configured
- Scope: Push and pull-request workflow with Python, native Debug/Release, and networking jobs


The Python package was installed in editable mode before running the core test suite, following the repository's standard `src/` package layout. The standalone networking integration was executed separately with dynamically assigned loopback ports.

Reproduce
---------

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest -q

cmake -S . -B build/release -DCMAKE_BUILD_TYPE=Release
cmake --build build/release --parallel 2
ctest --test-dir build/release --output-on-failure

cmake -S . -B build/debug -DCMAKE_BUILD_TYPE=Debug
cmake --build build/debug --parallel 2
ctest --test-dir build/debug --output-on-failure

bash tests/test_native.sh
bash tests/test_networking.sh
```

Verification scope
------------------

These results record the listed checks in the stated Linux x86-64 environment. GitHub Actions is configured for pushes and pull requests, with Python, native Debug/Release, and networking verification jobs.

The discrete-mathematics module provides executable computational examples. Compound mutations on shared Python data structures use caller-managed synchronization.

The GitHub Actions workflow runs the complete Python test suite on pushes and pull requests, alongside native Debug/Release builds and integration checks.
