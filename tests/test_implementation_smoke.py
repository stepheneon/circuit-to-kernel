"""Smoke tests for the public algorithm and systems modules."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(relative_path: str):
    """Import a standalone demonstration module by its repository-relative path."""
    path = ROOT / relative_path
    module_spec = spec_from_file_location(
        "project_module_" + path.stem.replace("-", "_"),
        path,
    )
    if module_spec is None or module_spec.loader is None:
        raise ImportError(f"Unable to load module: {path}")

    module = module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def test_data_structure_implementation_smoke():
    from structures import (
        BinarySearchTree,
        DynamicArray,
        HashTable,
        SinglyLinkedList,
        UnionFind,
    )

    array = DynamicArray()
    for value in range(5):
        array.append(value)
    assert len(array) == 5
    assert array[4] == 4

    linked_list = SinglyLinkedList()
    linked_list.append(1)
    linked_list.append(2)
    assert list(linked_list) == [1, 2]

    table = HashTable()
    table.put("a", 1)
    table.put("a", 2)
    assert table.get("a") == 2

    tree = BinarySearchTree()
    for value in [2, 1, 3]:
        tree.insert(value)
    assert tree.inorder() == [1, 2, 3]

    disjoint_sets = UnionFind(3)
    assert disjoint_sets.union(0, 1)
    assert disjoint_sets.find(0) == disjoint_sets.find(1)


def test_algorithm_implementation_smoke():
    from algorithms import (
        activity_selection, bfs, binary_search, coin_change_min, dfs,
        dijkstra, factorial, insertion_sort, kmp_search, kruskal_mst,
        linear_search, max_subarray_divide_conquer, merge_sort, quicksort,
        topological_sort,
    )

    cases = [
        (linear_search, ([1, 2, 3], 2), 1),
        (binary_search, ([1, 2, 3], 3), 2),
        (insertion_sort, ([3, 1, 2],), [1, 2, 3]),
        (merge_sort, ([3, 1, 2],), [1, 2, 3]),
        (quicksort, ([3, 1, 2],), [1, 2, 3]),
        (bfs, ({0: [1], 1: []}, 0), [0, 1]),
        (dfs, ({0: [1], 1: []}, 0), [0, 1]),
        (topological_sort, ({0: [1], 1: []},), [0, 1]),
        (factorial, (5,), 120),
        (max_subarray_divide_conquer, ([-2, 3, 4, -1],), 7),
        (activity_selection, ([(0, 2), (1, 3), (2, 4)],), [(0, 2), (2, 4)]),
        (coin_change_min, ([1, 3, 4], 6), 2),
        (kmp_search, ("xxabcxx", "abc"), 2),
    ]
    for implementation, arguments, expected in cases:
        assert implementation(*arguments) == expected

    assert dijkstra({0: [(1, 2)], 1: []}, 0)[1] == 2
    assert kruskal_mst(2, [(3, 0, 1)])[0] == 3


def test_network_framing_behavior():
    module = load_module("networking/tcp_framing_lab.py")
    payload = b"abc"
    assert module.parse(module.frame(payload)) == payload
