# CircuitToKernel

**Algorithms, Data Structures & Linux Systems Programming**

**Author:** Stephen Chen · **License:** MIT

CircuitToKernel is a computer science and systems-programming portfolio spanning Python, C17, C++20, Java, POSIX APIs, and x86-64 assembly. It brings together executable implementations across algorithms, data structures, discrete mathematics, native programming, operating-systems interfaces, computer architecture, and networking, supported by explicit interfaces, reproducible build workflows, and automated verification.

**Systems programming:** Linux/POSIX process management, thread lifecycle and synchronization, file-descriptor operations, and system-call interfaces.

## Technical coverage

| Area | Implementations and evidence |
|---|---|
| Discrete mathematics | Propositional logic, power sets, relations, induction checks, modular inverses, and pigeonhole-principle examples |
| Algorithms | Searching, sorting, recursion, graph traversal, shortest paths, minimum spanning trees, dynamic programming, greedy methods, and KMP |
| Data structures | Dynamic arrays, linked lists, stacks, queues, deques, hash tables, BSTs, AVL trees, heaps, priority queues, graphs, and union-find |
| C17 and C++20 | Allocation, pointers, bounds checking, RAII, smart-pointer ownership, templates, parsing, and static libraries |
| Operating systems and memory | POSIX processes and threads, mutexes, deadlock avoidance, file descriptors, virtual memory, cache locality, and memory layout |
| Computer architecture | x86-64 assembly, calling conventions, endianness, and integer representation |
| Networking | Local TCP/UDP services, stream framing, DNS lookup, HTTP requests, and integration/reliability checks |
| Java | Classes, generic types, collections, parsing, and executable behavior tests |

## Architecture maps

**C/C++ source-to-execution pipeline**

![C and C++ source-to-execution pipeline](docs/diagrams/02_source_to_execution.svg)

Diagram sources: [Graphviz DOT](docs/diagrams/02_source_to_execution.dot) · [Mermaid](docs/diagrams/02_source_to_execution.mmd).

**Local network request lifecycle**

```mermaid
sequenceDiagram
    participant Client
    participant DNS
    participant Server
    Client->>DNS: Resolve hostname
    DNS-->>Client: Return IP address
    Client->>Server: Establish TCP connection
    Client->>Server: Send HTTP request
    Server-->>Client: Return HTTP response
    Client->>Server: Close TCP connection
```

Diagram source: [`03_network_request.mmd`](docs/diagrams/03_network_request.mmd).

The repository's module organization and interface boundaries are documented in [Architecture](docs/architecture.md).

## Repository layout

```text
circuit-to-kernel/
├── src/
│   ├── ctk_algorithms/       # Algorithm implementations
│   ├── ctk_structures/      # Data-structure implementations
│   ├── algorithms.py        # Public algorithm import surface
│   └── structures.py        # Public data-structure import surface
├── discrete-math/           # Executable discrete-math examples
├── c/                       # C17 interfaces, implementations, and tests
├── cpp/                     # C++20 interfaces, implementations, and tests
├── java/                    # Java examples and behavior tests
├── assembly/                # x86-64 / System V ABI examples
├── os-lab/                  # POSIX process, threading, synchronization, and system-call programs
├── systems/                 # Representation and memory examples
├── networking/              # Local TCP/UDP and application-layer examples
├── tests/                   # Python, native, and integration tests
├── scripts/                 # Build and reproducibility helpers
├── docs/                    # Architecture, contracts, and verification
├── pyproject.toml
└── CMakeLists.txt
```

## Build and test

### Python

Requires Python 3.10 or later.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest -q
```

Example:

```python
from algorithms import dijkstra
from structures import AVLTree

tree = AVLTree()
for value in (8, 3, 10, 1, 6):
    tree.insert(value)
assert tree.inorder() == [1, 3, 6, 8, 10]

network = {"A": [("B", 4)], "B": []}
assert dijkstra(network, "A")["B"] == 4
```

### Native code

Native targets require Linux x86-64, CMake 3.20+, a C17/C++20 compiler, and JDK 21.

```bash
cmake -S . -B build/release -DCMAKE_BUILD_TYPE=Release
cmake --build build/release --parallel 2
ctest --test-dir build/release --output-on-failure
```

For a Debug build, use a separate build directory:

```bash
cmake -S . -B build/debug -DCMAKE_BUILD_TYPE=Debug
cmake --build build/debug --parallel 2
ctest --test-dir build/debug --output-on-failure
```

C and C++ implementation files are compiled into the separate static libraries `ctk_c_core` and `ctk_cpp_core`. Native tests include public headers and link against those libraries.

Run the additional native and loopback-network checks:

```bash
bash tests/test_native.sh
bash tests/test_networking.sh
```

## Verification at a glance

- **Full Python suite:** 204 tests passed (including networking reliability).
- **CMake / CTest:** 7/7 tests passed in both Release and Debug configurations.
- **Native systems and language checks:** C, C++, x86-64 assembly, POSIX process/thread programs, and Java checks passed.
- **Networking integration:** standalone TCP, UDP, HTTP, framing, and latency checks passed.

The environment, commands, and verification scope are recorded in [Verification Results](docs/verification-results.md).

## Technical documentation

- [Engineering Design FAQ — 33 questions on implementation decisions and evidence](docs/engineering-faq.md)
- [Programming interfaces and API contracts](docs/api-reference.md)
- [Architecture and module boundaries](docs/architecture.md)
- [CS foundations index](docs/foundations.md)
- [Algorithms and complexity](docs/algorithms.md)
- [Data structures and invariants](docs/data-structures.md)
- [Native interfaces and contracts](docs/native-interfaces.md)
- [Build and verification instructions](docs/build-and-test.md)
- [Verification results](docs/verification-results.md)

## Platform and execution model

Native systems examples target Linux x86-64 and the x86-64 System V ABI. Python data structures document single-operation behavior and caller-managed synchronization for compound operations on shared instances.

## Attribution and license

Copyright (c) 2026 Stephen Chen. Distributed under the MIT License; see [LICENSE](LICENSE).
