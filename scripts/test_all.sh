#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
cmake -S . -B build/release -DCMAKE_BUILD_TYPE=Release
cmake --build build/release --parallel "${BUILD_JOBS:-2}"
ctest --test-dir build/release --output-on-failure
python3 -m pip show circuit-to-kernel >/dev/null 2>&1 || { echo "Install first: python3 -m pip install -e .[test]" >&2; exit 2; }
python3 -m pytest -q
bash tests/test_native.sh
bash tests/test_networking.sh
echo "build, CTest, pytest, native, and networking checks PASS"
