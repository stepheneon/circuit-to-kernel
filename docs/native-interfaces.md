Native Interfaces and Contracts
===============================

The C and C++ code exposes declarations in `c/include/` and `cpp/include/`. Implementation files are compiled separately and linked through CMake static libraries.

C interface contracts
---------------------

`min_value`, `max_value`

- Behavior: Extremal values in integer range
- Complexity: O(n) time, O(1) space
- Ownership and error handling: Caller supplies readable range; empty range returns `INT_MAX` / `INT_MIN`

`range_alloc`

- Behavior: Allocate integer sequence `[0, n)`
- Complexity: O(n) time/space
- Ownership and error handling: `NULL` for n=0, overflow or allocation failure; caller calls `free()`

`passed`

- Behavior: Apply score threshold
- Complexity: O(1)
- Ownership and error handling: No allocation

`swap`

- Behavior: Exchange two integers
- Complexity: O(1)
- Ownership and error handling: NULL pointer or same pointer is a no-op; callers synchronize concurrent access

`heap_copy`

- Behavior: Deep-copy integer buffer
- Complexity: O(n)
- Ownership and error handling: NULL for invalid source, zero count, overflow, allocation failure; caller calls `free()`

`sum_ints`

- Behavior: Sum integer range
- Complexity: O(n)
- Ownership and error handling: Caller guarantees result fits `int`; signed overflow is otherwise undefined

`c_file_cli_sum`

- Behavior: Parse and sum signed decimals from file
- Complexity: O(input bytes)
- Ownership and error handling: Explicit exit status for missing arguments/file, invalid integers and sum overflow; closes file/frees buffers on every exit path


The interfaces expose allocation outcomes and caller-owned buffer lifetimes explicitly. Preconditions for caller-provided memory and synchronization responsibilities are documented in the corresponding headers.

C++20 interface contracts
-------------------------

`BankAccount`

- Behavior: Validated scalar balance using double precision
- Complexity: O(1) per operation
- Error behavior: Rejects negative or nonfinite values and deposit overflow

`FileNote`

- Behavior: Write one text record to a file
- Complexity: O(text bytes)
- Error behavior: `std::ofstream` closes through RAII; open/write failures throw; concurrent writes to a shared path require caller-managed coordination

`mean`

- Behavior: Arithmetic mean of integer vector
- Complexity: O(n)
- Error behavior: Empty input throws `invalid_argument`

`frequencies`

- Behavior: Count occurrences of string tokens
- Complexity: Expected O(n) map operations plus hashing
- Error behavior: Dynamic allocations may throw; uses `size_t` counts

`Node`/`sum`

- Behavior: Sum a smart-pointer-owned binary tree
- Complexity: O(n) time, O(h) stack
- Error behavior: Ownership enforced by `unique_ptr`; callers select values whose accumulated sum fits the return type

`clamp_value`

- Behavior: Bound an ordered value
- Complexity: O(1)
- Error behavior: Reversed bounds throw; inputs follow the ordered-value comparison contract

`parse_int_strict`

- Behavior: Parse full decimal integer
- Complexity: O(input bytes)
- Error behavior: Rejects extra whitespace/trailing tokens; invalid input and overflow throw distinct exceptions


CMake builds `ctk_c_core` and `ctk_cpp_core` as static libraries independent of whether tests are enabled. CTest executables include public headers and link against these libraries, keeping implementation translation units separately compiled.

Concurrency and system calls
----------------------------

- `os-lab/thread_mutex_lab.c` protects each increment with a pthread mutex, joins all launched threads and verifies the final count; an unguarded increment would be a data race.
- `os-lab/deadlock_avoidance_lab.c` enforces the lock acquisition order A → B and releases B → A to eliminate circular wait in this example. Thread errors cause a nonzero exit status.
- `os-lab/file_descriptor_lab.c` uses a uniquely created temporary file, unlinks it while open, handles interrupted/partial writes and closes the descriptor.
- `os-lab/fork_wait_lab.c` checks fork/wait failures and verifies the child's termination status.
- `os-lab/syscall_write_lab.c` loops until all bytes are written or a nonrecoverable error occurs.

Verification coverage
---------------------

Tests exercise normal and invalid inputs, allocation-size overflow guards, pointer aliasing, negative/nonfinite balance values, integer parser failures, and file-based CLI errors. Native tests use CTest, standalone build scripts and sanitizers where available. See [Verification Results](verification-results.md) for the specific runs and scope.
