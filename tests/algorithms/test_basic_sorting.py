from algorithms import bubble_sort, selection_sort, insertion_sort
SORTS = (bubble_sort, selection_sort, insertion_sort)


def test_all_basic_sorts_handle_unsorted_duplicates_and_negatives():
    data = [3, -1, 2, 3, 0, -1]
    for fn in SORTS:
        assert fn(data) == sorted(data)


def test_empty_single_and_already_sorted():
    for fn in SORTS:
        assert fn([]) == []
        assert fn([1]) == [1]
        assert fn([1, 2, 3]) == [1, 2, 3]


def test_input_is_not_mutated():
    data = [3, 2, 1]
    for fn in SORTS:
        original = data.copy()
        fn(data)
        assert data == original
