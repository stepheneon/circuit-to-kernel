import pytest
from math import inf
from algorithms import dijkstra


def test_shortest_paths_choose_better_indirect_route():
    g = {0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: [], 4: []}
    d = dijkstra(g, 0)
    assert d[0] == 0 and d[1] == 3 and (d[2] == 1) and (d[3] == 4) and (d[4] == inf)


def test_zero_weight_edges_are_supported():
    d = dijkstra({'a': [('b', 0)], 'b': []}, 'a')
    assert d['b'] == 0


def test_negative_weight_raises():
    with pytest.raises(ValueError):
        dijkstra({0: [(1, -1)], 1: []}, 0)
