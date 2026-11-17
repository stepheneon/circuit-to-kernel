from algorithms import activity_selection


def test_selects_max_compatible_set_for_example():
    intervals = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
    assert activity_selection(intervals) == [(1, 4), (5, 7), (8, 11), (12, 16)]


def test_empty_and_touching_intervals():
    assert activity_selection([]) == []
    assert activity_selection([(0, 1), (1, 2), (2, 3)]) == [(0, 1), (1, 2), (2, 3)]


def test_input_order_does_not_control_result():
    assert activity_selection([(2, 4), (0, 2), (1, 5)]) == [(0, 2), (2, 4)]
