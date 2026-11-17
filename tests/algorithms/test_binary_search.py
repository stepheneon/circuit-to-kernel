from algorithms import binary_search, recursive_binary_search


def _assert_valid(fn, a, target):
    """Check that the returned index actually points to a matching element."""
    i = fn(a, target)
    assert i != -1 and a[i] == target


def test_iterative_finds_boundaries_and_middle():
    a = [1, 3, 5, 7, 9]
    for x in a:
        _assert_valid(binary_search, a, x)


def test_recursive_matches_core_behavior():
    a = [1, 2, 2, 2, 3, 4]
    _assert_valid(recursive_binary_search, a, 2)
    assert recursive_binary_search(a, 8) == -1


def test_not_found_and_empty():
    assert binary_search([1, 3, 5], 2) == -1 and binary_search([], 2) == -1
