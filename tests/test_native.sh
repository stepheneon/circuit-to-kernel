#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
mkdir -p build
CFLAGS="-std=c17 -Wall -Wextra -Wpedantic -O0 -g"
CXXFLAGS="-std=c++20 -Wall -Wextra -Wpedantic -O0 -g"

gcc $CFLAGS c/memory_lab.c -o build/memory_lab && ./build/memory_lab >/dev/null
gcc $CFLAGS c/pointer_lab.c -o build/pointer_lab && ./build/pointer_lab >/dev/null
g++ $CXXFLAGS cpp/modern_cpp_lab.cpp -o build/modern_cpp_lab && ./build/modern_cpp_lab >/dev/null
gcc $CFLAGS assembly/sum_driver.c assembly/sum_x86_64.s -o build/sum_asm && ./build/sum_asm >/dev/null
gcc $CFLAGS -pthread os-lab/process_thread_lab.c -o build/process_thread_lab && ./build/process_thread_lab >/dev/null

for f in systems/endian_lab.c systems/integer_overflow_lab.c systems/cache_locality_lab.c systems/source_to_assembly.c c/stack_heap_addresses.c c/memory_safety_fixed.c assembly/calling_convention_demo.c os-lab/fork_wait_lab.c os-lab/thread_mutex_lab.c os-lab/file_descriptor_lab.c os-lab/syscall_write_lab.c os-lab/deadlock_avoidance_lab.c; do
  out="build/$(basename "${f%.c}")"
  gcc $CFLAGS -pthread "$f" -o "$out"
  "$out" >/dev/null
done

# C implementation behavior tests.
gcc $CFLAGS -Ic/include \
  c/src/01_array_stats.c c/src/02_dynamic_buffer.c \
  c/tests/test_c_implementations.c -o build/test_c_implementations
./build/test_c_implementations

gcc $CFLAGS -Ic/include \
  c/src/03_struct_record.c c/src/04_swap_pointers.c \
  c/src/06_heap_copy.c c/src/07_debug_bounds.c \
  c/tests/test_c_implementations_extended.c -o build/test_c_implementations_extended
./build/test_c_implementations_extended
gcc $CFLAGS c/src/05_file_cli_sum.c -o build/file_cli_sum
printf "2\n3\n5\n" > build/c_numbers.txt
test "$(./build/file_cli_sum build/c_numbers.txt)" = "sum=10"
bash tests/test_c_cli_behavior.sh build/file_cli_sum

# C++ implementation behavior tests.
g++ $CXXFLAGS -Icpp/include \
  cpp/src/01_vector_stats.cpp cpp/src/02_raii_resource.cpp \
  cpp/tests/test_cpp_implementations.cpp -o build/test_cpp_implementations
./build/test_cpp_implementations

g++ $CXXFLAGS -Icpp/include \
  cpp/src/03_bank_account.cpp cpp/src/04_word_frequency.cpp \
  cpp/src/05_smart_pointer_tree.cpp cpp/src/07_exception_parse.cpp \
  cpp/tests/test_cpp_implementations_extended.cpp -o build/test_cpp_implementations_extended
./build/test_cpp_implementations_extended

# Java implementation behavior tests.
mkdir -p build/java
javac -d build/java java/src/OopLab.java
java -cp build/java OopLab >/dev/null
javac -d build/java java/src/BankAccount.java java/tests/BankAccountTest.java
java -cp build/java BankAccountTest
javac -d build/java java/src/*.java java/tests/JavaImplementationBehaviorTest.java
java -cp build/java JavaImplementationBehaviorTest

python3 systems/bits_and_representation.py >/dev/null
python3 systems/virtual_memory_lab.py >/dev/null
bash assembly/generate_assembly.sh >/dev/null
echo "native systems and language checks PASS"
