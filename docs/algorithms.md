- Algorithms: Grouped Implementations
===================================

Canonical implementations live under [`src/ctk_algorithms/`](../src/ctk_algorithms/). The existing import surface `from algorithms import ...` remains available.

[`searching.py`](../src/ctk_algorithms/searching.py)

- Algorithms: linear, binary, recursive binary search
- Core complexity / contract: O(n) linear; O(log n) binary; binary search requires sorted input

[`sorting.py`](../src/ctk_algorithms/sorting.py)

- Algorithms: bubble, selection, insertion, merge, quicksort
- Core complexity / contract: O(n²) worst-case for elementary sorts; merge O(n log n); quicksort expected O(n log n), worst O(n²)

[`graph_traversal.py`](../src/ctk_algorithms/graph_traversal.py)

- Algorithms: BFS, DFS, topological order
- Core complexity / contract: O(V+E); topological order rejects directed cycles

[`weighted_graphs.py`](../src/ctk_algorithms/weighted_graphs.py)

- Algorithms: Dijkstra, Kruskal MST
- Core complexity / contract: Heap Dijkstra O((V+E) log V) under typical adjacency assumptions; Kruskal O(E log E); negative Dijkstra weights rejected

[`recursion.py`](../src/ctk_algorithms/recursion.py)

- Algorithms: factorial, maximum subarray
- Core complexity / contract: Factorial O(n) recursion; maximum subarray O(n log n) time

[`optimization.py`](../src/ctk_algorithms/optimization.py)

- Algorithms: activity selection, minimum coin change
- Core complexity / contract: Greedy interval selection O(n log n); DP coin change O(amount × number of coins)

[`string_matching.py`](../src/ctk_algorithms/string_matching.py)

- Algorithms: KMP prefix table and search
- Core complexity / contract: O(text length + pattern length), O(pattern length) additional space


These functions use ordinary Python exceptions for invalid element comparisons. Dijkstra explicitly rejects negative/nonfinite weights. The max-subarray function rejects empty inputs; coin change returns `-1` for unreachable positive amounts. Sorting methods return new lists, rather than mutating the caller's input.

The implementations are independently tested with boundary cases, deterministic random inputs, and cross-checks against independent oracles such as `sorted()`, `heapq`, and standard library string matching.
