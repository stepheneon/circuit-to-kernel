import pytest
from structures import PriorityQueue


def test_lower_numeric_priority_is_returned_first():
    q = PriorityQueue()
    q.push(5, 'low')
    q.push(1, 'high')
    q.push(3, 'mid')
    assert len(q) == 3 and [q.pop(), q.pop(), q.pop()] == ['high', 'mid', 'low']


def test_priority_queue_accepts_negative_priorities():
    q = PriorityQueue()
    q.push(0, 'zero')
    q.push(-2, 'urgent')
    assert q.pop() == 'urgent' and q.pop() == 'zero'


def test_empty_pop_raises():
    with pytest.raises(IndexError):
        PriorityQueue().pop()


def test_equal_priorities_stable_fifo_even_for_unorderable_payloads():
    q = PriorityQueue()
    payloads = [{'a': 1}, {'b': 2}, [3, 4]]
    for payload in payloads:
        q.push(7, payload)
    assert len(q) == 3
    assert [q.pop(), q.pop(), q.pop()] == payloads
    assert len(q) == 0


def test_mixed_priorities_ties_and_repeated_push_pop():
    q = PriorityQueue()
    q.push(4, {'label': 'first-four'})
    q.push(2, {'label': 'first-two'})
    q.push(4, {'label': 'second-four'})
    q.push(2, {'label': 'second-two'})
    assert q.pop() == {'label': 'first-two'}
    q.push(2, {'label': 'third-two'})
    assert [q.pop() for _ in range(4)] == [
        {'label': 'second-two'},
        {'label': 'third-two'},
        {'label': 'first-four'},
        {'label': 'second-four'},
    ]
    assert len(q) == 0
    with pytest.raises(IndexError):
        q.pop()
    q.push(0, {'reused': True})
    assert q.pop() == {'reused': True}
    with pytest.raises(IndexError):
        q.pop()


def test_equal_priority_does_not_call_payload_comparison():

    class NoCompare:

        def __lt__(self, other):
            raise AssertionError('PriorityQueue should not compare payloads')

        def __le__(self, other):
            raise AssertionError('PriorityQueue should not compare payloads')
    a, b = (NoCompare(), NoCompare())
    q = PriorityQueue()
    q.push(1, a)
    q.push(1, b)
    assert q.pop() is a
    assert q.pop() is b
