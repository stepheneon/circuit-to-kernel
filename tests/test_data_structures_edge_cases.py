"""Additional edge-case tests for the consolidated data-structure implementations."""

import pytest

from structures import DynamicArray, HashTable, PriorityQueue, UnionFind


@pytest.mark.parametrize("capacity", [0, -1, 1.5, "4", None, True])
def test_dynamic_array_rejects_invalid_capacity(capacity):
    with pytest.raises(ValueError, match="capacity must be a positive integer"):
        DynamicArray(capacity)


@pytest.mark.parametrize("buckets", [0, -1, -9, 1.5, "3", None, True])
def test_hash_table_rejects_invalid_bucket_count(buckets):
    with pytest.raises(ValueError, match="buckets must be a positive integer"):
        HashTable(buckets)


def test_hash_table_handles_collisions_updates_and_missing_keys():
    class CollisionKey:
        def __init__(self, value):
            self.value = value

        def __hash__(self):
            return 3

        def __eq__(self, other):
            return isinstance(other, CollisionKey) and self.value == other.value

    table = HashTable(1)
    for value in range(8):
        table.put(CollisionKey(value), value)

    for value in range(8):
        table.put(CollisionKey(value), value * 10)

    assert len(table) == 8
    assert [table.get(CollisionKey(value)) for value in range(8)] == [
        value * 10 for value in range(8)
    ]
    with pytest.raises(KeyError):
        table.get(CollisionKey(99))


def test_priority_queue_is_stable_for_unorderable_payloads():
    queue = PriorityQueue()
    first = {"first": True}
    second = {"second": True}
    third = [3]

    queue.push(5, first)
    queue.push(2, third)
    queue.push(5, second)

    assert queue.pop() is third
    assert queue.pop() is first
    assert queue.pop() is second
    assert len(queue) == 0

    with pytest.raises(IndexError):
        queue.pop()


@pytest.mark.parametrize("size", [-1, 1.5, "3", None, True])
def test_union_find_rejects_invalid_size(size):
    with pytest.raises(ValueError, match="size must be a non-negative integer"):
        UnionFind(size)


def test_union_find_validates_indices_and_tracks_components():
    sets = UnionFind(4)
    assert sets.component_count == 4
    assert sets.union(0, 1)
    assert sets.union(2, 3)
    assert sets.component_count == 2
    assert not sets.union(0, 1)
    assert sets.component_count == 2

    with pytest.raises(IndexError):
        sets.find(4)
    with pytest.raises(TypeError):
        sets.find(True)
