# CircuitToKernel — Engineering questions

Algorithms, data structures, native execution, and network interfaces

I built CircuitToKernel to connect foundational computer science ideas with the conditions under which software actually behaves correctly. These are the design questions that guided the implementation, the edge cases I chose to test, and the trade-offs I would want another engineer to examine.

The answers link directly to the implementation and tests, so a reader can follow the reasoning into the code.

## Architecture and correctness contracts

**1. What is the central engineering problem behind CircuitToKernel?**

What ties these modules together is a concern with contracts that remain valid beyond one successful run. A search routine needs a precise input assumption; a container must preserve its internal structure after a failed operation; a socket program must cope with partial messages. I kept the Python algorithms, native libraries, process labs, and networking code in distinct modules because each has a different boundary to make visible. You can follow a question from its API through the implementation to the test that challenges it. The project is organized around those connections rather than around a checklist of languages.

Code and tests: [`docs/architecture.md`](../docs/architecture.md) · [`src/algorithms.py`](../src/algorithms.py) · [`src/structures.py`](../src/structures.py) · [`CMakeLists.txt`](../CMakeLists.txt)

**2. Why separate implementations by computing layer rather than language alone?**

I could have grouped everything by Python, C, C++, and Java. That would make navigation easy by language, but it would obscure why the pieces belong together. The more useful progression is from algorithmic assumptions to data representation, resource ownership, execution, and network communication. The build follows the same separation: pytest exercises Python contracts, compiled tests exercise native interfaces, and network tests launch real processes. Each layer has a way to fail that the previous one cannot explain on its own.

Code and tests: [`docs/architecture.md`](../docs/architecture.md) · [`CMakeLists.txt`](../CMakeLists.txt)

**3. How is 'correct result' distinguished from 'correct behavior'?**

Getting the expected answer once is a weak test of a stateful implementation. A heap can return the smallest item while an earlier failed comparison has already damaged its structure. Similarly, a sort can produce the right ordering yet unexpectedly change a caller's list. That is why the tests check invariants and operation sequences, not only outputs: AVL heights, heap state after exceptions, invalid indices, and independent algorithm oracles. I try to write tests that would reject a plausible wrong implementation, not tests that merely repeat an example I already know works.

Code and tests: [`tests/test_algorithm_oracles.py`](../tests/test_algorithm_oracles.py) · [`tests/test_structures_contracts.py`](../tests/test_structures_contracts.py)

**4. How are assumptions made visible to callers?**

A caller should not have to guess whether an operation accepts negative weights, unsorted inputs, or out-of-range indices. Binary search requires ordered data; Dijkstra checks edge weights before running; native interfaces state buffer ownership. I prefer to validate the conditions that determine the meaning of an operation before modifying state, then specify what the caller sees on rejection. That makes API behavior predictable and helps separate an invalid request from an implementation bug.

Code and tests: [`src/ctk_algorithms/searching.py`](../src/ctk_algorithms/searching.py) · [`src/ctk_algorithms/weighted_graphs.py`](../src/ctk_algorithms/weighted_graphs.py)

## Algorithms and proof obligations

**5. Why implement both linear and binary search?**

Binary search is faster only after someone has established the ordering contract. Linear search can inspect an arbitrary sequence in O(n) time; binary search can reduce a sorted search interval in O(log n) time. The interesting part is not memorizing two loops. It is being able to justify why one half of the interval contains no valid answer after each comparison. I kept both iterative and recursive versions so the same invariant could be examined across different control flows and checked against a simpler reference.

Code and tests: [`src/ctk_algorithms/searching.py`](../src/ctk_algorithms/searching.py)

**6. What design trade-offs become visible when comparing sorting algorithms?**

The sorting implementations make different trade-offs visible. Merge sort uses extra storage for a predictable O(n log n) bound and retains stable order by selecting from the left on equality. The quicksort implementation builds lower, equal, and higher partitions around a pivot; it returns a new list but can still encounter quadratic behavior on unfavorable partitions. Elementary sorts offer useful contrasts. I deliberately use consistent sorted-copy semantics so the tests can ask two separate questions: is the output ordered, and did the function preserve the input it was given?

Code and tests: [`src/ctk_algorithms/sorting.py`](../src/ctk_algorithms/sorting.py) · [`tests/algorithms/test_merge_sort.py`](../tests/algorithms/test_merge_sort.py)

**7. Why do BFS and DFS require different execution structures?**

BFS and DFS both walk a graph, but their data structures express different choices. A FIFO queue gives BFS its layer-by-layer order; a stack lets DFS pursue a branch before returning. I mark vertices when they enter the BFS queue so cycles do not schedule the same work repeatedly. The iterative DFS implementation pushes neighbors in reverse order to make traversal order predictable. Those small decisions are part of the algorithm's observable behavior, and the tests include cycles and missing start vertices rather than only a clean acyclic graph.

Code and tests: [`src/ctk_algorithms/graph_traversal.py`](../src/ctk_algorithms/graph_traversal.py) · [`tests/algorithms/test_breadth_first_search.py`](../tests/algorithms/test_breadth_first_search.py)

**8. How is shortest-path correctness protected against unsuitable input?**

Dijkstra's algorithm depends on nonnegative edge weights. I check that condition over the supplied graph, including disconnected parts, before the search begins; validating only the edges reached from the start would give the API inconsistent behavior. The heap carries a sequence number so equal distances do not force arbitrary vertex labels to be compared. Obsolete heap entries are ignored when a better distance has already been found. For confidence in the result, the tests use a separate repeated-relaxation reference rather than running a second copy of Dijkstra.

Code and tests: [`src/ctk_algorithms/weighted_graphs.py`](../src/ctk_algorithms/weighted_graphs.py) · [`tests/test_algorithm_oracles.py`](../tests/test_algorithm_oracles.py)

**9. Why is Kruskal's algorithm paired with Union-Find?**

Kruskal's algorithm repeatedly asks one question: would this edge join two components or create a cycle? Union-Find answers it without searching the growing tree after every candidate. The implementation sorts edges, uses rank and path compression, and accepts an edge only when its endpoints have different representatives. For small graphs, a brute-force spanning-tree check provides an independent comparison. I also test disconnected graphs because returning a short list of edges must not be mistaken for returning a spanning tree.

Code and tests: [`src/ctk_algorithms/weighted_graphs.py`](../src/ctk_algorithms/weighted_graphs.py) · [`src/ctk_structures/union_find.py`](../src/ctk_structures/union_find.py)

**10. What makes topological ordering more than a traversal problem?**

Topological sorting is a dependency problem, not simply a traversal order. Kahn's algorithm removes vertices only when their incoming prerequisites have been cleared. I include vertices that appear only as adjacency targets when calculating indegrees, then check whether every vertex was emitted. If not, a cycle remains and the routine reports it. Tests check the precedence constraints, not one prescribed output sequence, because a directed acyclic graph can have several valid topological orders.

Code and tests: [`src/ctk_algorithms/graph_traversal.py`](../src/ctk_algorithms/graph_traversal.py) · [`tests/algorithms/test_topological_sort.py`](../tests/algorithms/test_topological_sort.py)

**11. What determines whether a greedy strategy is appropriate?**

A greedy rule needs a reason to be correct. In activity selection, taking the compatible interval that finishes earliest leaves as much room as possible for the next choice; that rule admits an exchange argument. Coin change is different: repeatedly taking the largest available denomination can fail for an arbitrary coin system, so the implementation uses a dynamic-programming recurrence over amounts. I put these approaches side by side to show that algorithm choice follows the structure of the problem, not a preference for shorter code.

Code and tests: [`src/ctk_algorithms/optimization.py`](../src/ctk_algorithms/optimization.py) · [`tests/algorithms/test_greedy_algorithms.py`](../tests/algorithms/test_greedy_algorithms.py)

**12. Why does KMP maintain a prefix-function table?**

The KMP prefix table records information that a naive string search would throw away after a mismatch. At each pattern position, it describes the longest proper prefix that is also a suffix, allowing the search to resume without repeating comparisons already implied by the matched prefix. The implementation separates pattern preprocessing from scanning the text, giving the usual O(n + m) time bound. Tests compare behavior with `str.find` on overlapping matches, empty patterns, and other boundary cases. The complexity claim comes from the algorithm, while those tests check the concrete implementation.

Code and tests: [`src/ctk_algorithms/string_matching.py`](../src/ctk_algorithms/string_matching.py) · [`tests/algorithms/test_knuth_morris_pratt.py`](../tests/algorithms/test_knuth_morris_pratt.py)

## Data structures and representation invariants

**13. Why model a dynamic array's capacity explicitly?**

A dynamic array usually gives O(1) indexed access, but an append can occasionally trigger an O(n) copy. I made size and capacity distinct fields and used geometric growth so that append is O(1) amortized across a sequence. The implementation uses a Python list as the storage substrate; the point is to expose the capacity policy and its cost, not to disguise the language runtime as a native allocator. Resizing prepares replacement storage before making it live, and index checks cover ordinary and negative indices.

Code and tests: [`src/ctk_structures/dynamic_array.py`](../src/ctk_structures/dynamic_array.py) · [`tests/data_structures/test_dynamic_array.py`](../tests/data_structures/test_dynamic_array.py)

**14. Why implement singly and doubly linked lists separately?**

The difference between singly and doubly linked lists is easiest to see in the operations each can support efficiently. A tail pointer gives a singly linked list quick append and prepend, while a doubly linked list stores predecessor information that makes certain removals simpler at the cost of another link per node. I test more than the sequence of values: head, tail, next, and previous pointers must still agree after the first insertion and the last removal. Empty-state transitions are where these invariants are easy to overlook.

Code and tests: [`src/ctk_structures/singly_linked_list.py`](../src/ctk_structures/singly_linked_list.py) · [`src/ctk_structures/doubly_linked_list.py`](../src/ctk_structures/doubly_linked_list.py)

**15. How does the hash table handle collisions and growth?**

Hash collisions are expected behavior, not an exceptional case. The table uses separate chaining and grows when insertion would push its load factor above 0.75. The more interesting question is what happens if a key's hash function raises halfway through that growth. Rehashing into replacement buckets before swapping them into the active table preserves the old structure until the work is complete. I test deliberate collisions and failing hash callbacks separately; they probe lookup correctness and exception safety rather than just average-case speed.

Code and tests: [`src/ctk_structures/hash_table.py`](../src/ctk_structures/hash_table.py) · [`tests/data_structures/test_hash_table.py`](../tests/data_structures/test_hash_table.py)

**16. Why does AVL insertion maintain heights and perform rotations?**

An unbalanced search tree can become a chain even while its in-order traversal looks perfectly sorted. The AVL implementation maintains cached subtree heights and rotates after insertions when the balance condition is violated. That extra bookkeeping buys a logarithmic height bound. To test it, I recompute heights from the children instead of trusting the cached values, then check both balance and BST ordering after insertion sequences. A sorted output by itself would miss the structural failure the AVL policy is meant to prevent.

Code and tests: [`src/ctk_structures/avl_tree.py`](../src/ctk_structures/avl_tree.py) · [`tests/data_structures/test_avl_tree.py`](../tests/data_structures/test_avl_tree.py)

**17. What is the rationale for preserving state when heap comparisons fail?**

A comparator is executable code and can throw. Mutating a heap one swap at a time before all necessary comparisons succeed risks leaving a partially rearranged structure. Here the heap determines its insertion or sift-down path first, then commits the moves after the comparisons have succeeded. That approach costs a little temporary bookkeeping but gives a clearer state-preservation rule. I check normal ordering against `heapq` and use targeted comparator failures to examine what remains in the heap when an operation is rejected.

Code and tests: [`src/ctk_structures/min_heap.py`](../src/ctk_structures/min_heap.py) · [`tests/test_failure_state_integrity.py`](../tests/test_failure_state_integrity.py)

**18. Why add a sequence number to priority-queue entries?**

A priority queue should not require its payloads to be orderable. If entries were stored as `(priority, payload)`, equal priorities could cause Python to compare dictionaries or other objects with no meaningful ordering. I use `(priority, insertion_sequence, payload)` instead. The sequence number makes ties stable, so items with equal priority come out in insertion order. The tests deliberately use payloads that cannot be compared to make sure this is an API guarantee rather than an accident of convenient test values.

Code and tests: [`src/ctk_structures/priority_queue.py`](../src/ctk_structures/priority_queue.py) · [`tests/data_structures/test_priority_queue.py`](../tests/data_structures/test_priority_queue.py)

**19. What does Union-Find demonstrate about amortized reasoning?**

Union by rank and path compression are best understood over many operations, not by timing a single `find`. Together they give the familiar O(α(n)) amortized bound, but individual calls can still do different amounts of work. The implementation keeps a component count and changes it only when two different sets merge. Randomized connectivity checks compare the resulting partition against a simple set-based model. That test examines the abstract relation—who is connected to whom—without depending on the particular forest shape chosen internally.

Code and tests: [`src/ctk_structures/union_find.py`](../src/ctk_structures/union_find.py) · [`tests/data_structures/test_union_find.py`](../tests/data_structures/test_union_find.py)

**20. How are representations chosen for queues, graphs, and search trees?**

I choose these representations according to the operations they need to support. `deque` avoids shifting elements for FIFO removal; adjacency lists fit algorithms that enumerate neighbors and use O(V + E) storage; an ordinary BST makes insertion-order effects visible, while an AVL tree pays for balancing. A complexity claim without a representation and workload is incomplete. The tests therefore connect the stated costs to concrete operations, including the structural invariants that make those costs plausible.

Code and tests: [`src/ctk_structures/queue.py`](../src/ctk_structures/queue.py) · [`src/ctk_structures/graph.py`](../src/ctk_structures/graph.py) · [`src/ctk_structures/binary_search_tree.py`](../src/ctk_structures/binary_search_tree.py)

## Native execution, operating-system interfaces, and machine representation

**21. What changes when moving from container semantics to C memory?**

Native code introduces obligations that a correct arithmetic formula cannot settle. The caller and callee need to agree on allocation size, who owns a returned buffer, when it is freed, and what happens after an error. The C functions make those agreements explicit: allocated copies are returned under stated conditions, while other operations work on caller-owned addresses. I test invalid sizes and integer-overflow guards because multiplying a count by an element size can be wrong before a pointer is ever dereferenced.

Code and tests: [`c/include/`](../c/include/) · [`c/src/`](../c/src/) · [`docs/native-interfaces.md`](../docs/native-interfaces.md)

**22. What engineering role does RAII play in the C++ modules?**

RAII makes resource ownership visible in the type and scope. In the C++ examples, `std::ofstream` owns a file handle and `std::unique_ptr` owns tree nodes, so cleanup follows normal returns and exception unwinding without an extra deletion protocol. I still check whether open and write operations succeeded; closing a file correctly is not the same thing as persisting the intended bytes. This separation between cleanup and successful work becomes more important when the resource is shared or the operation has external effects.

Code and tests: [`cpp/include/raii_resource.hpp`](../cpp/include/raii_resource.hpp) · [`cpp/src/02_raii_resource.cpp`](../cpp/src/02_raii_resource.cpp) · [`cpp/include/smart_pointer_tree.hpp`](../cpp/include/smart_pointer_tree.hpp)

**23. Why distinguish parsing validity from numeric range checking?**

Parsing `17x` as 17 may look harmless until the rest of the program treats that input as validated. The strict integer parser requires the entire string to be consumed and distinguishes malformed input from an out-of-range value. The C file-processing example applies the same discipline to missing files, invalid numbers, and arithmetic overflow, with explicit exit outcomes. I regard the accepted input language and the error categories as part of the interface, not as secondary details left to whichever conversion function happens to be convenient.

Code and tests: [`cpp/include/strict_int_parser.hpp`](../cpp/include/strict_int_parser.hpp) · [`cpp/src/07_exception_parse.cpp`](../cpp/src/07_exception_parse.cpp) · [`c/src/05_file_cli_sum.c`](../c/src/05_file_cli_sum.c)

**24. What is the distinction between a process and a thread in these examples?**

A new process and a new thread change different things. The fork/wait labs make process identity, exit status, and separate address spaces observable; the pthread examples share memory and therefore require synchronization for shared mutations. Both forms of execution also create lifetime questions: which resource remains open, which actor waits, and which operation can fail? The exercises check system-call returns and join outcomes instead of treating process creation as infallible.

Code and tests: [`os-lab/fork_wait_lab.c`](../os-lab/fork_wait_lab.c) · [`os-lab/process_thread_lab.c`](../os-lab/process_thread_lab.c) · [`os-lab/thread_mutex_lab.c`](../os-lab/thread_mutex_lab.c)

**25. Why is a consistent lock order a design decision?**

Two correct-looking critical sections can deadlock if they acquire the same locks in opposite orders. The example uses one rule—acquire A before B, release in reverse—so the illustrated two-lock case cannot form a circular wait. I chose to make that ordering explicit rather than rely on how threads happen to be scheduled during a test. The program checks lock and join results as well, because a concurrency demonstration is only useful if its own execution and failure paths are observable.

Code and tests: [`os-lab/deadlock_avoidance_lab.c`](../os-lab/deadlock_avoidance_lab.c) · [`os-lab/thread_mutex_lab.c`](../os-lab/thread_mutex_lab.c)

**26. What do file-descriptor examples reveal about partial operations?**

A single `write` call does not promise to transfer every requested byte. The descriptor examples keep a count of progress, retry interrupted calls where appropriate, and stop on nonrecoverable errors rather than silently truncating data. Another lab unlinks a temporary pathname while the descriptor is still open, showing that an active open-file reference and a directory name have different lifetimes. Those behaviors are easy to miss behind a high-level stream interface, yet they matter whenever a system depends on complete file or network output.

Code and tests: [`os-lab/file_descriptor_lab.c`](../os-lab/file_descriptor_lab.c) · [`os-lab/syscall_write_lab.c`](../os-lab/syscall_write_lab.c)

**27. What does assembly contribute beyond a compiled high-level program?**

The assembly exercise gives me a concrete view of a function boundary. A C driver calls an x86-64 assembly routine, so argument registers, return values, linkage, and calling conventions are visible rather than abstract language rules. A companion script shows compiler-generated assembly for comparison. It is a compact way to connect a source signature to actual machine-level obligations and to recognize that the details depend on the target architecture and ABI.

Code and tests: [`assembly/sum_x86_64.s`](../assembly/sum_x86_64.s) · [`assembly/sum_driver.c`](../assembly/sum_driver.c) · [`assembly/generate_assembly.sh`](../assembly/generate_assembly.sh)

**28. How does examining integer representation improve software reasoning?**

Values cross boundaries as bytes, not as source-language expressions. Signed width, endianness, alignment, and overflow rules decide how those bytes should be interpreted. The representation exercises inspect memory layout and integer behavior to make the distinction visible. For example, signed overflow in C cannot safely be treated as guaranteed wraparound, and a serialized integer needs an explicit byte order. These observations inform later decisions about portable file formats and network protocols.

Code and tests: [`systems/endian_lab.c`](../systems/endian_lab.c) · [`systems/integer_overflow_lab.c`](../systems/integer_overflow_lab.c) · [`systems/memory_layout.c`](../systems/memory_layout.c)

## Networking and reproducible verification

**29. Why does TCP framing belong in an application-level design?**

TCP delivers an ordered stream of bytes, so it is a mistake to treat one `recv` as one message. The framing example sends a four-byte network-order length followed by a payload; the receiver waits until it has both a complete header and the declared body. The repository also exercises TCP/UDP echo behavior, DNS, and HTTP over loopback. I use endpoint-level tests because a parser that works on one complete buffer may still fail when the same bytes arrive in several pieces.

Code and tests: [`networking/tcp_framing_lab.py`](../networking/tcp_framing_lab.py) · [`networking/echo_client.py`](../networking/echo_client.py) · [`networking/echo_server.py`](../networking/echo_server.py)

**30. How are networking tests made reproducible across local machines?**

A networking test can fail because its environment is poorly controlled, even when the application is correct. The harness uses loopback endpoints and dynamically chosen ports rather than assuming a particular port is free. Startup, communication, and shutdown have time bounds. I also test a timeout scenario in which a child process owns a listening socket, then terminate the process group so the next test does not inherit a stray server. Reliable cleanup is part of a reproducible test, not an afterthought.

Code and tests: [`tests/test_networking_reliability.py`](../tests/test_networking_reliability.py) · [`tests/networking_integration.py`](../tests/networking_integration.py)

**31. How should readers interpret the reported test results?**

I read a passing test as evidence about a specified behavior under a specified environment. The project combines pytest, compiled C/C++ checks, Java and assembly builds, and subprocess networking tests; each examines a different interface. The verification notes record the commands and platform for the runs that were actually executed. That makes the results reproducible without implying that a green run covers all inputs, machines, or thread schedules. What matters is whether someone else can locate the contract and run the test that challenges it.

Code and tests: [`docs/verification-results.md`](../docs/verification-results.md) · [`docs/build-and-test.md`](../docs/build-and-test.md)

## Systems synthesis and next design questions

**32. What connects these modules into one engineering approach?**

The progression across the repository is deliberate. Algorithms start with preconditions and proof ideas; containers turn those assumptions into representation invariants; C/C++ add ownership and lifetime rules; processes and sockets introduce partial operations and independently executing components. At every stage the question changes, but the habit remains the same: define what should hold, identify what could invalidate it, and write a check that would notice. That is the systems perspective I wanted the project to make visible.

Code and tests: [`docs/foundations.md`](../docs/foundations.md) · [`docs/architecture.md`](../docs/architecture.md) · [`tests/test_algorithm_oracles.py`](../tests/test_algorithm_oracles.py)

**33. Which questions naturally follow from this foundation?**

The natural next questions involve state that crosses more than one boundary. What should a program report if an update partly succeeds? How can a test force the interleaving that breaks a lock assumption? Which changes can a new process reconstruct after the old one exits? These questions lead from individual algorithms and interfaces toward persistence and recovery. VoltStore takes up that next layer with a storage index, a mutation log, concurrent requests, and defined restart behavior.

Code and tests: [`tests/test_failure_state_integrity.py`](../tests/test_failure_state_integrity.py) · [`os-lab/thread_mutex_lab.c`](../os-lab/thread_mutex_lab.c)
