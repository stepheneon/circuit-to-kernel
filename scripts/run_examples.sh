#!/usr/bin/env bash
# Run the native demonstration programs after an out-of-source CMake build.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
BUILD_DIR="${P0_BUILD_DIR:-$ROOT/build}"
if [[ "$BUILD_DIR" != /* ]]; then BUILD_DIR="$ROOT/$BUILD_DIR"; fi
for exe in memory_lab pointer_lab modern_cpp_lab asm_sum process_thread_lab; do
  if [[ ! -x "$BUILD_DIR/$exe" ]]; then
    echo "Missing executable: $BUILD_DIR/$exe" >&2
    echo 'Build first: cmake -S . -B build/Debug -DCMAKE_BUILD_TYPE=Debug && cmake --build build/Debug' >&2
    echo 'Then run: P0_BUILD_DIR=build/Debug bash scripts/run_examples.sh' >&2
    exit 2
  fi
done
python3 systems/bits_and_representation.py
"$BUILD_DIR/memory_lab"
"$BUILD_DIR/pointer_lab"
"$BUILD_DIR/modern_cpp_lab"
"$BUILD_DIR/asm_sum"
"$BUILD_DIR/process_thread_lab"
# CMake/CTest compiles the Java test classes; this script runs the standalone
# OopLab demonstration separately while keeping class files outside the repository.
if [[ -f "$BUILD_DIR/OopLab.class" ]]; then
  java -cp "$BUILD_DIR" OopLab
else
  JAVA_TMP="$(mktemp -d "${TMPDIR:-/tmp}/p0-oop-lab.XXXXXX")"
  trap 'rm -rf "$JAVA_TMP"' EXIT
  javac -d "$JAVA_TMP" java/src/OopLab.java
  java -cp "$JAVA_TMP" OopLab
fi
