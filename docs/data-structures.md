Data Structures: APIs and Complexity
====================================

Each data structure lives in [`src/ctk_structures/`](../src/ctk_structures/). The installable `structures` module preserves one public import surface.

`n` is stored element count, `h` is search-tree height, and `α(n)` is the inverse Ackermann function. Hashing bounds assume well-distributed, stable hash values. Compound operations on shared instances use caller-managed synchronization.

[`dynamic_array.py`](../src/ctk_structures/dynamic_array.py) · `DynamicArray`

- Design choice: Capacity doubles to amortize allocation
- Operations: append, index, iterate
- Complexity: O(1) amortized append; O(1) index; O(n) iterate/resize
- Invalid-input behavior: Invalid capacity/index raises `ValueError`/`IndexError`; allocation errors propagate

[`singly_linked_list.py`](../src/ctk_structures/singly_linked_list.py) · `SinglyLinkedList`

- Design choice: Tail pointer avoids linear-time append
- Operations: prepend, append, remove first
- Complexity: O(1), O(1), O(n)
- Invalid-input behavior: Missing element returns `False`

[`doubly_linked_list.py`](../src/ctk_structures/doubly_linked_list.py) · `DoublyLinkedList`

- Design choice: Prev pointers permit constant-time head detach
- Operations: append, pop left
- Complexity: O(1), O(1)
- Invalid-input behavior: Empty removal raises `IndexError`

[`stack.py`](../src/ctk_structures/stack.py) · `Stack`

- Design choice: Dynamic list favors locality
- Operations: push, pop, peek
- Complexity: O(1) amortized
- Invalid-input behavior: Empty pop/peek raises `IndexError`

[`queue.py`](../src/ctk_structures/queue.py) · `Queue`

- Design choice: `collections.deque` avoids front shifting
- Operations: enqueue, dequeue
- Complexity: O(1)
- Invalid-input behavior: Empty dequeue raises `IndexError`

[`deque.py`](../src/ctk_structures/deque.py) · `Deque`

- Design choice: Block-linked deque supports both ends
- Operations: append, appendleft, pop, popleft
- Complexity: O(1) at ends
- Invalid-input behavior: Empty removal raises `IndexError`

[`hash_table.py`](../src/ctk_structures/hash_table.py) · `HashTable`

- Design choice: Separate chaining, grow above load factor 0.75
- Operations: put, get
- Complexity: Expected O(1), worst O(n)
- Invalid-input behavior: Invalid bucket count raises `ValueError`; missing key raises `KeyError`

[`binary_search_tree.py`](../src/ctk_structures/binary_search_tree.py) · `BinarySearchTree`

- Design choice: Iterative traversal prevents deep-recursion failures
- Operations: insert, contains, inorder
- Complexity: O(h), O(h), O(n); h up to n
- Invalid-input behavior: Requires comparable values; duplicate keys ignored

[`avl_tree.py`](../src/ctk_structures/avl_tree.py) · `AVLTree`

- Design choice: Cached heights and rotations bound tree height
- Operations: insert, inorder
- Complexity: O(log n), O(n)
- Invalid-input behavior: Requires comparable values; duplicate keys ignored

[`min_heap.py`](../src/ctk_structures/min_heap.py) · `MinHeap`

- Design choice: Array heap avoids per-node allocation
- Operations: push, pop
- Complexity: O(log n), O(log n)
- Invalid-input behavior: Empty pop raises `IndexError`; comparison failures preserve existing heap

[`priority_queue.py`](../src/ctk_structures/priority_queue.py) · `PriorityQueue`

- Design choice: Sequence tie-breaker avoids comparing payloads
- Operations: push, pop
- Complexity: O(log n), O(log n)
- Invalid-input behavior: Empty pop raises `IndexError`

[`graph.py`](../src/ctk_structures/graph.py) · `Graph`

- Design choice: Adjacency lists preserve parallel edges
- Operations: add_edge
- Complexity: O(1) amortized; O(V+E) storage
- Invalid-input behavior: Unhashable vertices fail before mutation; an undirected self-loop is recorded twice

[`union_find.py`](../src/ctk_structures/union_find.py) · `UnionFind`

- Design choice: Path compression plus union by rank
- Operations: find, union
- Complexity: O(α(n)) amortized
- Invalid-input behavior: Out-of-range indices raise `IndexError`; noninteger indices raise `TypeError`


Invariants and test coverage
----------------------------

The tests verify capacity doubling, index bounds, linked-node pointers, FIFO/LIFO behavior, heap ordering, hash collisions/rehashing, binary-tree ordering, AVL rotations and heights, stable priority ties, directed/undirected graph edges, and disjoint-set connectivity. Model-based operations compare selected results against Python built-ins with fixed seeds.

Memory and concurrency
----------------------

Allocation failures propagate as `MemoryError`, preserving explicit error semantics. Compound operations on shared instances use caller-managed synchronization; synchronize access at the call site when multiple threads or tasks may mutate the same container.

Exception-state guarantees
--------------------------

`Graph.add_edge` validates vertex hashability before writing adjacency lists. `MinHeap.push` and `MinHeap.pop` compute sift paths before rearranging storage, preserving existing heap contents when comparisons raise exceptions. A resize in `HashTable.put` is staged in fresh bucket storage and published only after rehashing succeeds. These guarantees assume key hashing/equality and item comparisons do not modify objects as side effects.
