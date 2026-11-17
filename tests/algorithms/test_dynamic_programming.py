from algorithms import coin_change_min


def test_minimum_coin_count():
    assert coin_change_min([1, 3, 4], 6) == 2
    assert coin_change_min([1, 5, 10], 18) == 5


def test_zero_impossible_and_negative_amount():
    assert coin_change_min([2], 0) == 0
    assert coin_change_min([2], 3) == -1
    assert coin_change_min([1], -1) == -1


def test_non_positive_coin_values_are_ignored():
    assert coin_change_min([0, -3, 2], 4) == 2
