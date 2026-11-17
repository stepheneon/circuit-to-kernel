import pytest
from algorithms import max_subarray_divide_conquer


def test_crossing_best_subarray():
    assert max_subarray_divide_conquer([-2, 3, 4, -1]) == 7


def test_all_negative_and_single_value():
    assert max_subarray_divide_conquer([-5, -2, -9]) == -2
    assert max_subarray_divide_conquer([4]) == 4


def test_empty_input_raises():
    with pytest.raises(ValueError):
        max_subarray_divide_conquer([])
