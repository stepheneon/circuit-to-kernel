import pytest
from structures import Deque


def test_both_ends_and_length():
    d = Deque()
    d.append(2)
    d.appendleft(1)
    d.append(3)
    assert len(d) == 3
    assert d.popleft() == 1
    assert d.pop() == 3
    assert d.pop() == 2
    assert len(d) == 0


def test_interleaved_end_operations():
    d = Deque()
    d.appendleft('b')
    d.appendleft('a')
    d.append('c')
    assert d.pop() == 'c' and d.popleft() == 'a' and (d.pop() == 'b')


def test_empty_operations_raise():
    d = Deque()
    with pytest.raises(IndexError):
        d.pop()
    with pytest.raises(IndexError):
        d.popleft()
