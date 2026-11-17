#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
printf '[C] memory_lab\n'
gcc -std=c17 -Wall -Wextra -Werror -O2 c/memory_lab.c -o build/memory_lab
printf '[C] pointer_lab\n'
gcc -std=c17 -Wall -Wextra -Werror -O2 c/pointer_lab.c -o build/pointer_lab
printf '[C++] modern_cpp_lab\n'
g++ -std=c++20 -Wall -Wextra -Werror -O2 cpp/modern_cpp_lab.cpp -o build/modern_cpp_lab
printf '[ASM] x86-64 sum\n'
gcc -Wall -Wextra -Werror -O2 assembly/sum_driver.c assembly/sum_x86_64.s -o build/asm_sum
printf '[OS] process/thread lab\n'
gcc -std=c17 -Wall -Wextra -Werror -O2 -pthread os-lab/process_thread_lab.c -o build/process_thread_lab
printf '[Java] OopLab\n'
javac -d build java/src/OopLab.java
printf 'Build complete.\n'
