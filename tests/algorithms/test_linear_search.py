from algorithms import linear_search


def test_returns_first_matching_index():
    assert linear_search([4, 2, 2, 9], 2) == 1


def test_not_found_and_empty_return_minus_one():
    assert linear_search([1, 2, 3], 8) == -1
    assert linear_search([], 8) == -1


def test_handles_first_and_last_positions():
    assert linear_search(['a', 'b', 'c'], 'a') == 0
    assert linear_search(['a', 'b', 'c'], 'c') == 2
