""": deterministic independent oracles and stateful invariants.

These tests are additive to, not substitutes for, existing implementation tests.
Fixed seeds ensure reproducibility and the result never depends on test order.
"""
from __future__ import annotations
import heapq
import itertools
import random
from collections import deque

import pytest
from algorithms import (
    binary_search, recursive_binary_search, insertion_sort, merge_sort,
    quicksort, kmp_search, dijkstra, kruskal_mst, topological_sort,
    max_subarray_divide_conquer, coin_change_min,
)
from structures import (
    DynamicArray, SinglyLinkedList, DoublyLinkedList, HashTable,
    MinHeap, PriorityQueue, BinarySearchTree, AVLTree, UnionFind,
)


def test_sorts_searches_and_subarrays_against_independent_oracles():
    rng = random.Random(230301)
    for length in range(36):
        for _ in range(6):
            values = [rng.randrange(-40, 41) for _ in range(length)]
            expected = sorted(values)
            for sorter in (insertion_sort, merge_sort, quicksort):
                assert sorter(values) == expected
            for target in (-41, -3, 0, 23, 41):
                for search in (binary_search, recursive_binary_search):
                    found = search(expected, target)
                    assert (found == -1) == (target not in expected)
                    if found != -1:
                        assert expected[found] == target
            if values:
                brute = max(sum(values[i:j]) for i in range(length)
                            for j in range(i + 1, length + 1))
                assert max_subarray_divide_conquer(values) == brute
    with pytest.raises(ValueError):
        max_subarray_divide_conquer([])
    with pytest.raises(ValueError):
        quicksort([float('nan')])


def test_kmp_matches_builtin_find_including_empty_pattern():
    rng = random.Random(230302)
    alphabet = 'abac'
    for _ in range(600):
        text = ''.join(rng.choices(alphabet, k=rng.randrange(0, 55)))
        pattern = ''.join(rng.choices(alphabet, k=rng.randrange(0, 13)))
        assert kmp_search(text, pattern) == text.find(pattern)


def test_dynamic_array_and_linked_lists_against_python_lists():
    rng = random.Random(230303)
    arr = DynamicArray(1)
    singly = SinglyLinkedList()
    doubly = DoublyLinkedList()
    expected = []
    for _ in range(220):
        val = rng.randrange(-100, 100)
        arr.append(val)
        singly.append(val)
        doubly.append(val)
        expected.append(val)
        assert len(arr) == len(singly) == len(doubly) == len(expected)
        assert list(arr) == list(singly) == list(doubly) == expected
        assert arr[-1] == val
    with pytest.raises(IndexError):
        _ = arr[len(arr)]
    with pytest.raises(IndexError):
        _ = arr[-len(arr)-1]
    for val in expected:
        assert singly.remove_first(val)
        assert doubly.pop_left() == val
    assert len(singly) == len(doubly) == 0
    assert not singly.remove_first(123456)
    with pytest.raises(IndexError):
        doubly.pop_left()


def test_hash_table_rehash_overwrite_collision_and_missing():
    class Key:
        def __init__(self, x): self.x = x
        def __hash__(self): return 7
        def __eq__(self, other): return isinstance(other, Key) and self.x == other.x
    table = HashTable(1)
    expected = {}
    for i in range(160):
        value = 10 - i
        table.put(Key(i), value)
        expected[i] = value
    for i in range(0, 160, 3):
        table.put(Key(i), i * 10)
        expected[i] = i * 10
    assert len(table) == len(expected)
    for i, value in expected.items():
        assert table.get(Key(i)) == value
    with pytest.raises(KeyError):
        table.get(Key(-1))


def test_heap_and_priority_queue_against_heapq():
    rng = random.Random(230305)
    heap = MinHeap()
    control = []
    for _ in range(480):
        if not control or rng.random() < 0.70:
            x = rng.randrange(-80, 80)
            heap.push(x)
            heapq.heappush(control, x)
        else:
            assert heap.pop() == heapq.heappop(control)
        assert len(heap) == len(control)
    while control:
        assert heap.pop() == heapq.heappop(control)
    with pytest.raises(IndexError):
        heap.pop()
    queue = PriorityQueue()
    control = []
    for i in range(120):
        priority = rng.randint(-4, 4)
        payload = {'id': i}  # incomparable payload; stable tie ordering
        queue.push(priority, payload)
        heapq.heappush(control, (priority, i, payload))
    while control:
        assert queue.pop() is heapq.heappop(control)[2]
    with pytest.raises(IndexError):
        queue.pop()


def test_bst_avl_and_union_find_invariants():
    rng = random.Random(230306)
    values = list(range(100))
    rng.shuffle(values)
    bst, avl = BinarySearchTree(), AVLTree()
    for val in values:
        bst.insert(val)
        avl.insert(val)
    for val in values[:10]:  # duplicate inserts have set semantics
        bst.insert(val)
        avl.insert(val)
    assert bst.inorder() == avl.inorder() == list(range(100))
    assert all(bst.contains(x) for x in values)
    assert not bst.contains(101)
    def validate_avl(node):
        if node is None:
            return 0
        left, right = validate_avl(node.left), validate_avl(node.right)
        assert abs(left - right) <= 1
        assert node.height == max(left, right) + 1
        if node.left: assert node.left.value < node.value
        if node.right: assert node.value < node.right.value
        return node.height
    validate_avl(avl.root)
    uf = UnionFind(50)
    components = [set([i]) for i in range(50)]
    for _ in range(100):
        a, b = rng.randrange(50), rng.randrange(50)
        before = next(c for c in components if a in c)
        other = next(c for c in components if b in c)
        expected_different = before is not other
        assert uf.union(a, b) is expected_different
        if expected_different:
            components.remove(before)
            components.remove(other)
            components.append(before | other)
    for i, j in itertools.product(range(50), repeat=2):
        assert (uf.find(i) == uf.find(j)) == any(i in c and j in c for c in components)


def test_graph_algorithms_against_bellman_ford_and_bruteforce_mst():
    rng = random.Random(230307)
    for n in range(1, 8):
        for _ in range(25):
            graph = {v: [] for v in range(n)}
            for u in range(n):
                for v in range(n):
                    if u != v and rng.random() < .27:
                        graph[u].append((v, rng.randint(0, 18)))
            actual = dijkstra(graph, 0)
            best = {v: float('inf') for v in range(n)}
            best[0] = 0
            for _ in range(n - 1):
                for u in graph:
                    for v, w in graph[u]:
                        best[v] = min(best[v], best[u] + w)
            assert actual == best
    for n in range(1, 6):
        for _ in range(15):
            # n-1 seeded spanning-chain edges plus additional weighted edges
            edges = [(rng.randrange(1, 20), i, i+1) for i in range(n-1)]
            edges += [(rng.randrange(1, 20), i, j) for i in range(n)
                      for j in range(i+2, n) if rng.random() < .45]
            total, chosen = kruskal_mst(n, edges)
            assert len(chosen) == n-1
            brute = float('inf')
            for subset in itertools.combinations(edges, n-1):
                roots = list(range(n))
                def find(x):
                    while roots[x] != x:
                        x = roots[x]
                    return x
                for _, u, v in subset:
                    roots[find(u)] = find(v)
                if len({find(x) for x in range(n)}) == 1:
                    brute = min(brute, sum(w for w, _, _ in subset))
            assert total == brute
    with pytest.raises(ValueError):
        dijkstra({0: [(1, -1)], 1: []}, 0)
    with pytest.raises(ValueError):
        kruskal_mst(3, [(1, 0, 1)])
    with pytest.raises(ValueError):
        topological_sort({'a': ['a']})


def test_coin_change_small_brute_oracle():
    from collections import deque as _deque
    rng = random.Random(230308)
    for _ in range(150):
        coins = sorted(set(rng.randint(1, 8) for _ in range(3)))
        amount = rng.randint(0, 30)
        queue = _deque([(0, 0)])
        seen = {0}
        expected = -1
        while queue:
            count, cur = queue.popleft()
            if cur == amount:
                expected = count
                break
            for c in coins:
                if cur + c <= amount and cur + c not in seen:
                    seen.add(cur + c)
                    queue.append((count+1, cur+c))
        assert coin_change_min(iter(coins), amount) == expected
