from algorithms import kmp_prefix, kmp_search


def test_prefix_table_for_repeated_pattern():
    assert kmp_prefix('ababaca') == [0, 0, 1, 2, 3, 0, 1]


def test_search_start_middle_overlap_and_missing():
    assert kmp_search('abcxx', 'abc') == 0
    assert kmp_search('xxabcxx', 'abc') == 2
    assert kmp_search('aaaaa', 'aaa') == 0
    assert kmp_search('abcdef', 'xyz') == -1


def test_empty_pattern_matches_at_zero():
    assert kmp_search('anything', '') == 0
