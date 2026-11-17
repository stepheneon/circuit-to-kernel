from algorithms import quicksort


def test_sort_duplicates_negatives():
    a = [5, 1, 5, -2, 0, 3, 3]
    assert quicksort(a) == sorted(a)


def test_empty_single_and_equal_values():
    assert quicksort([]) == []
    assert quicksort([1]) == [1]
    assert quicksort([2, 2, 2]) == [2, 2, 2]


def test_does_not_mutate_input():
    a = [2, 1]
    before = a.copy()
    quicksort(a)
    assert a == before
