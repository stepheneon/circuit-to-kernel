#!/usr/bin/env bash
set -euo pipefail
mkdir -p build
gcc -O0 -fno-omit-frame-pointer -S -masm=intel systems/source_to_assembly.c -o build/source_to_assembly_O0.s
gcc -O2 -S -masm=intel systems/source_to_assembly.c -o build/source_to_assembly_O2.s
gcc -O0 -fno-omit-frame-pointer -S -masm=intel assembly/calling_convention_demo.c -o build/calling_convention_demo.s
echo "Generated assembly under build/. Compare O0 vs O2 and inspect argument registers."
