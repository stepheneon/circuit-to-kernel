from algorithms import dfs


def test_depth_first_follows_neighbor_order():
    g = {0: [1, 2], 1: [3], 2: [4], 3: [], 4: []}
    assert dfs(g, 0) == [0, 1, 3, 2, 4]


def test_cycle_does_not_repeat_vertices():
    g = {0: [1], 1: [2], 2: [0]}
    assert dfs(g, 0) == [0, 1, 2]


def test_missing_start_returns_empty():
    assert dfs({0: []}, 1) == []
