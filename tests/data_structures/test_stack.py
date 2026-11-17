import pytest
from structures import Stack


def test_lifo_push_pop_peek_and_length():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert len(s) == 3 and s.peek() == 3
    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1] and len(s) == 0


def test_empty_pop_and_peek_raise():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()
