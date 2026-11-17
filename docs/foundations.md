Implementation and test index
=============================

This index maps the main technical topics to the source files and tests that exercise them.

Discrete mathematics

- Implementation: [`discrete-math/discrete_lab.py`](../discrete-math/discrete_lab.py): logic, sets, relations, induction checks, modular inverses, pigeonhole principle
- Verification: Executable computational examples

Algorithmic design and analysis

- Implementation: [`src/ctk_algorithms/`](../src/ctk_algorithms/): search, sort, graph traversal, shortest paths, MST, dynamic programming
- Verification: [`tests/algorithms/`](../tests/algorithms/), [`test_algorithm_oracles.py`](../tests/test_algorithm_oracles.py)

Data structures

- Implementation: [`src/ctk_structures/`](../src/ctk_structures/): 13 distinct container and graph implementations
- Verification: [`tests/data_structures/`](../tests/data_structures/), [`test_structures_contracts.py`](../tests/test_structures_contracts.py)

Memory and pointer behavior

- Implementation: [`c/src/`](../c/src/), [`c/include/`](../c/include/), [`c/memory_lab.c`](../c/memory_lab.c)
- Verification: CTest `c_core_behavior`, `c_extended_behavior`; sanitizer checks in native verification

Modern C++

- Implementation: [`cpp/src/`](../cpp/src/), [`cpp/include/`](../cpp/include/): RAII, templates, parsing, ownership
- Verification: CTest `cpp_core_behavior`, `cpp_extended_behavior`

Operating systems

- Implementation: [`os-lab/`](../os-lab/): process and thread lifecycle, file descriptors, synchronization
- Verification: [`tests/test_native.sh`](../tests/test_native.sh), plus native CMake targets

Computer architecture

- Implementation: [`assembly/`](../assembly/), [`systems/`](../systems/)
- Verification: CMake `asm_sum` target and native checks

Networking

- Implementation: [`networking/`](../networking/): TCP/UDP echo, HTTP request, framing
- Verification: [`tests/networking_integration.py`](../tests/networking_integration.py), [`tests/test_networking_reliability.py`](../tests/test_networking_reliability.py)

Java and OOP

- Implementation: [`java/src/`](../java/src/)
- Verification: [`java/tests/`](../java/tests/), JDK/CTest execution


Implementation scope
--------------------

The repository brings together executable work in algorithms, data structures, discrete mathematics, native programming, operating-systems concepts, computer architecture, and networking. Native systems examples target Linux x86-64.
