import pytest
from structures import DoublyLinkedList


def test_append_pop_left_preserves_fifo_and_links():
    x = DoublyLinkedList()
    [x.append(v) for v in [1, 2, 3]]
    assert list(x) == [1, 2, 3] and len(x) == 3
    assert x.head.prev is None and x.tail.next is None
    assert x.pop_left() == 1 and list(x) == [2, 3]
    assert x.head.prev is None and len(x) == 2


def test_pop_until_empty_resets_head_and_tail():
    x = DoublyLinkedList()
    x.append('a')
    assert x.pop_left() == 'a'
    assert len(x) == 0
    assert x.head is None and x.tail is None


def test_empty_pop_raises():
    with pytest.raises(IndexError):
        DoublyLinkedList().pop_left()
