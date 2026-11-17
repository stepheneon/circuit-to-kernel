from algorithms import bfs


def test_breadth_first_layer_order():
    g = {0: [1, 2], 1: [3], 2: [4], 3: [], 4: []}
    assert bfs(g, 0) == [0, 1, 2, 3, 4]


def test_cycle_does_not_repeat_vertices():
    g = {0: [1], 1: [2], 2: [0]}
    assert bfs(g, 0) == [0, 1, 2]


def test_missing_start_returns_empty_and_disconnected_is_unvisited():
    g = {0: [1], 1: [], 2: []}
    assert bfs(g, 9) == []
    assert 2 not in bfs(g, 0)
