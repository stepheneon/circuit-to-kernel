import pytest
from algorithms import *


def test_search_sort():
    a = [5, 1, 4, 2, 3]
    assert linear_search(a, 4) == 2
    assert binary_search([1, 2, 3, 4, 5], 4) == 3
    for fn in (insertion_sort, merge_sort, quicksort):
        assert fn(a) == [1, 2, 3, 4, 5]


def test_graph_traversals_and_topological():
    g = {'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': []}
    assert bfs(g, 'a')[0] == 'a' and set(bfs(g, 'a')) == set(g)
    assert dfs(g, 'a')[0] == 'a' and set(dfs(g, 'a')) == set(g)
    order = topological_sort(g)
    pos = {v: i for i, v in enumerate(order)}
    assert all((pos[u] < pos[v] for u, vs in g.items() for v in vs))
    with pytest.raises(ValueError):
        topological_sort({'a': ['b'], 'b': ['a']})


def test_shortest_path_mst():
    g = {0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: []}
    assert dijkstra(g, 0)[3] == 4
    total, edges = kruskal_mst(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (5, 1, 3), (3, 2, 3)])
    assert total == 6 and len(edges) == 3


def test_recursion_greedy_dp_string():
    assert factorial(5) == 120
    assert activity_selection([(1, 3), (2, 4), (3, 5), (0, 7)]) == [(1, 3), (3, 5)]
    assert coin_change_min([1, 3, 4], 6) == 2
    assert kmp_search('ababcabcabababd', 'ababd') == 10
