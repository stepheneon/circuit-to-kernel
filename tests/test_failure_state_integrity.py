"""Regression tests for failures that must not partially mutate containers."""

import pytest

from structures import Graph, HashTable, MinHeap


def test_graph_rejects_unhashable_destination_without_side_effects():
    graph = Graph()
    graph.add_edge("a", "b")
    before = {key: list(values) for key, values in graph.adj.items()}
    with pytest.raises(TypeError):
        graph.add_edge("a", [])
    assert graph.adj == before
    with pytest.raises(TypeError):
        graph.add_edge([], "c")
    assert graph.adj == before


def test_min_heap_push_incomparable_value_is_atomic():
    heap = MinHeap()
    for number in (5, 2, 9, 1, 3):
        heap.push(number)
    before = list(heap._data)
    with pytest.raises(TypeError):
        heap.push("not a number")
    assert heap._data == before
    assert [heap.pop() for _ in range(5)] == [1, 2, 3, 5, 9]


def test_min_heap_pop_comparison_failure_is_atomic():
    class FailingComparison:
        def __init__(self, key):
            self.key = key
            self.fail = False

        def __lt__(self, other):
            if self.fail or other.fail:
                raise ValueError("ordering unavailable")
            return self.key < other.key

    heap = MinHeap()
    items = [FailingComparison(i) for i in (3, 1, 4, 2)]
    for item in items:
        heap.push(item)
    before = list(heap._data)
    for item in items:
        item.fail = True
    with pytest.raises(ValueError, match="ordering unavailable"):
        heap.pop()
    assert len(heap) == len(before)
    assert all(actual is original for actual, original in zip(heap._data, before))


def test_hash_table_rehash_failure_retains_original_entries():
    class ChangeableHash:
        def __init__(self, number):
            self.number = number
            self.raise_on_hash = False

        def __hash__(self):
            if self.raise_on_hash:
                raise ValueError("hash unavailable")
            return self.number

        def __eq__(self, other):
            return isinstance(other, ChangeableHash) and self.number == other.number

    table = HashTable(2)
    key = ChangeableHash(1)
    table.put(key, "retained")
    previous_buckets = table._buckets
    key.raise_on_hash = True
    with pytest.raises(ValueError, match="hash unavailable"):
        table.put(ChangeableHash(2), "new")
    assert table._buckets is previous_buckets
    assert len(table) == 1
    key.raise_on_hash = False
    assert table.get(key) == "retained"
