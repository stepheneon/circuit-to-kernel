import pytest
from structures import Queue


def test_fifo_enqueue_dequeue_and_length():
    q = Queue()
    [q.enqueue(v) for v in [1, 2, 3]]
    assert len(q) == 3
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [1, 2, 3]
    assert len(q) == 0


def test_interleaved_operations_keep_fifo():
    q = Queue()
    q.enqueue('a')
    q.enqueue('b')
    assert q.dequeue() == 'a'
    q.enqueue('c')
    assert q.dequeue() == 'b' and q.dequeue() == 'c'


def test_empty_dequeue_raises():
    with pytest.raises(IndexError):
        Queue().dequeue()
