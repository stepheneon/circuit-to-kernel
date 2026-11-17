import pytest
from structures import MinHeap


def test_push_pop_produces_sorted_order():
    h = MinHeap()
    values = [5, 1, 4, 1, 3, 2]
    for v in values:
        h.push(v)
    assert len(h) == len(values)
    assert [h.pop() for _ in values] == sorted(values)


def test_interleaved_push_pop_keeps_heap_property():
    h = MinHeap()
    [h.push(v) for v in [4, 2, 6]]
    assert h.pop() == 2
    h.push(1)
    assert [h.pop(), h.pop(), h.pop()] == [1, 4, 6]


def test_empty_pop_raises():
    with pytest.raises(IndexError):
        MinHeap().pop()
