from algorithms import merge_sort


def test_sort_duplicates_negatives_and_odd_length():
    a = [5, -1, 3, 3, 2, 8, 0]
    assert merge_sort(a) == sorted(a)


def test_empty_single_and_already_sorted():
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]


def test_does_not_mutate_input():
    a = [3, 1, 2]
    before = a.copy()
    merge_sort(a)
    assert a == before
