#!/usr/bin/env bash
set -euo pipefail
# CMake provides the executable; test_native.sh may provide a different path.
if [[ $# -ne 1 ]]; then echo 'expected executable path' >&2; exit 2; fi
exe="$(realpath "$1")"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
printf '2\n3\n5\n' > "$dir/positives.txt"
printf '%s\n' '-8' '3' '5' > "$dir/mixed.txt"
: > "$dir/empty.txt"
printf '%s\n' '2' 'not-an-integer' > "$dir/invalid.txt"
printf '%s\n' '999999999999999999999999999999999999' > "$dir/out_of_range.txt"
printf '%s\n' '9223372036854775807' '1' > "$dir/sum_overflow.txt"
[[ "$("$exe" "$dir/positives.txt")" == 'sum=10' ]]
[[ "$("$exe" "$dir/mixed.txt")" == 'sum=0' ]]
[[ "$("$exe" "$dir/empty.txt")" == 'sum=0' ]]
set +e
"$exe" "$dir/invalid.txt" >"$dir/out" 2>"$dir/err"; status=$?
set -e
[[ $status -eq 4 ]] && grep -q 'invalid integer or an overflowing sum' "$dir/err"
set +e
"$exe" "$dir/out_of_range.txt" >"$dir/out" 2>"$dir/err"; status=$?
set -e
[[ $status -eq 4 ]] && grep -q 'invalid integer or an overflowing sum' "$dir/err"
set +e
"$exe" "$dir/sum_overflow.txt" >"$dir/out" 2>"$dir/err"; status=$?
set -e
[[ $status -eq 4 ]] && grep -q 'invalid integer or an overflowing sum' "$dir/err"
set +e
"$exe" >"$dir/out" 2>"$dir/err"; status=$?
set -e
[[ $status -eq 2 ]] && grep -q 'usage:' "$dir/err"
set +e
"$exe" "$dir/missing.txt" >"$dir/out" 2>"$dir/err"; status=$?
set -e
[[ $status -eq 3 ]] && grep -q 'fopen' "$dir/err"
echo 'C CLI behavior PASS (normal, negative, empty, malformed input, integer overflow, missing argument/file)'
