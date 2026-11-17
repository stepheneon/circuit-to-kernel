import pytest
from structures import DynamicArray


def test_append_resizes_and_preserves_order():
    a = DynamicArray(1)
    for i in range(20):
        a.append(i)
    assert len(a) == 20
    assert a.capacity >= 20
    assert list(a) == list(range(20))


def test_indexing_supports_negative_and_rejects_out_of_range():
    a = DynamicArray(2)
    a.append('a')
    a.append('b')
    assert a[0] == 'a' and a[-1] == 'b'
    with pytest.raises(IndexError):
        _ = a[2]
    with pytest.raises(IndexError):
        _ = a[-3]


def test_capacity_must_be_positive():
    with pytest.raises(ValueError):
        DynamicArray(0)
