#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
for command_name in cmake ctest gcc g++ javac java python3 bash; do
  command -v "$command_name" >/dev/null 2>&1 || { echo "Missing prerequisite: $command_name" >&2; exit 2; }
done
python3 -m pytest --version >/dev/null 2>&1 || { echo "Missing Python dependency: pytest" >&2; exit 2; }
python3 -m pip show circuit-to-kernel >/dev/null 2>&1 || { echo "Install package first: python3 -m pip install -e .[test]" >&2; exit 2; }
[[ "$(uname -s)" == Linux && "$(uname -m)" == x86_64 ]] || { echo "Requires Linux x86-64" >&2; exit 2; }
WORK="$(mktemp -d "${TMPDIR:-/tmp}/circuit-to-kernel-verify.XXXXXXXX")"
cleanup() { if [[ "${KEEP_BUILD:-0}" == 1 ]]; then echo "Builds retained at $WORK"; else rm -rf "$WORK"; fi; }
trap cleanup EXIT
for kind in Debug Release; do
  cmake -S "$ROOT" -B "$WORK/$kind" -DCMAKE_BUILD_TYPE="$kind"
  cmake --build "$WORK/$kind" --parallel "${BUILD_JOBS:-2}"
  ctest --test-dir "$WORK/$kind" --output-on-failure
done
python3 -m pytest -q
bash tests/test_native.sh
bash tests/test_networking.sh
echo "Reproducibility checks passed on this Linux x86-64 environment."
