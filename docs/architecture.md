Architecture and module boundaries
==================================

CircuitToKernel organizes subject-focused implementations into independently buildable modules with explicit interfaces and reproducible verification paths.

```text
circuit-to-kernel/
├── src/
│   ├── ctk_structures/          # One file per data structure
│   ├── ctk_algorithms/          # Implementations grouped by algorithm family
│   ├── structures.py           # Public data-structure entry point
│   └── algorithms.py           # Public algorithm entry point
├── c/
│   ├── include/                # C contracts and ownership expectations
│   ├── src/                    # C translation units
│   └── tests/
├── cpp/
│   ├── include/                # C++ interfaces, header-defined templates
│   ├── src/
│   └── tests/
├── java/                       # Java sources and executable tests
├── assembly/                   # x86-64/System V ABI
├── os-lab/                     # Processes, synchronization and syscalls
├── networking/                 # Loopback TCP/UDP, DNS and HTTP examples
├── systems/                    # Representation and memory examples
├── tests/                      # Python and network regression tests
├── scripts/                    # Repeatable verification helpers
├── docs/                       # Engineering contracts and test reports
├── pyproject.toml              # Standard Python package metadata
└── CMakeLists.txt              # Native build graph and CTest
```

Module map
----------

```mermaid
flowchart TB
    subgraph Python[Python implementations]
        StructureAPI[structures.py] --> DS[ctk_structures: 13 modules]
        AlgorithmAPI[algorithms.py] --> ALG[ctk_algorithms: 7 groups]
    end

    subgraph Native[Native implementations]
        CH[c/include] --> CLIB[ctk_c_core static library]
        CS[c/src] --> CLIB
        CPPH[cpp/include] --> CPPLIB[ctk_cpp_core static library]
        CPPS[cpp/src] --> CPPLIB
        CLIB --> CT[C behavior tests]
        CPPLIB --> CPPT[C++ behavior tests]
    end

    subgraph Other[Runtime and system modules]
        JVM[Java classes] --> JTEST[Java behavior tests]
        OS[POSIX threads and syscalls]
        NET[TCP / UDP / HTTP]
        ASM[x86-64 assembly]
    end

    DS --> PYTEST[pytest]
    ALG --> PYTEST
    NET --> PYTEST
    CT --> CTEST[CTest]
    CPPT --> CTEST
    JTEST --> CTEST
```

Diagram source: [`module_architecture.mmd`](diagrams/module_architecture.mmd).

Interface rules
---------------

The Python source tree follows the standard installable `src/` layout. Client code imports `structures` or `algorithms`, which expose named functions and classes from their corresponding domain packages. Tests and downstream applications use the same public import interface after installation.

For C and C++, `CMakeLists.txt` builds `ctk_c_core` and `ctk_cpp_core` from independent translation units. Native tests include only public headers, then link the libraries. `BUILD_TESTING=OFF` allows building libraries without test targets.

The operating-systems modules implement process creation and lifecycle management, POSIX thread synchronization, file-descriptor operations, and system-call interactions. The networking modules implement TCP/UDP socket communication, DNS resolution, HTTP requests, and stream framing. The programs use explicit resource management and controlled execution lifecycles.

Concurrency and error-handling contracts
----------------------------------------

Python containers validate documented preconditions. `Graph.add_edge` rejects unhashable vertices before changing adjacency lists; `MinHeap` computes comparison paths before committing insertions/removals; `HashTable` stages rehashing before replacing current storage. Custom objects should preserve stable hashing/equality behavior and avoid side effects during comparisons.

Compound updates on shared Python container instances use caller-managed synchronization. The POSIX examples separately demonstrate explicit synchronization primitives, including mutex protection and lock-order discipline.

Repository scope
----------------

Compilation and test results apply to the environments listed in [Verification](verification-results.md). The repository brings together executable implementations across algorithms, data structures, native programming, operating-systems interfaces, computer architecture, and network programming.
