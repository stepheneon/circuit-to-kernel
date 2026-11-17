""": executable contracts for algorithms formerly failing on edge cases."""
import math
import pytest
from algorithms import bfs, dfs, topological_sort, dijkstra, quicksort, kruskal_mst, coin_change_min


def test_dijkstra_tie_mixed_vertex_types():
    graph = {0: [('one', 1), (2, 1)], 'one': [], 2: []}
    assert dijkstra(graph, 0) == {0: 0, 'one': 1, 2: 1}


def test_dijkstra_tie_unorderable_custom_vertices():
    a, b = object(), object()
    assert dijkstra({0: [(a, 2), (b, 2)], a: [], b: []}, 0) == {0: 0, a: 2, b: 2}


def test_dijkstra_ties_and_zero_weight_cycles():
    graph = {'a': [('b', 0), ('c', 0)], 'b': [('c', 0)], 'c': [('a', 0)]}
    assert dijkstra(graph, 'a') == {'a': 0, 'b': 0, 'c': 0}


@pytest.mark.parametrize('weight', [-1, -0.1, -math.inf])
def test_dijkstra_rejects_negative_edges_even_when_unreachable(weight):
    with pytest.raises(ValueError):
        dijkstra({'a': [], 'far': [('x', weight)], 'x': []}, 'a')


@pytest.mark.parametrize('weight', [math.nan, math.inf])
def test_dijkstra_rejects_nonfinite_weights(weight):
    with pytest.raises(ValueError, match='finite'):
        dijkstra({'a': [('b', weight)], 'b': []}, 'a')


def test_dijkstra_neighbors_may_be_implicit_and_start_may_be_isolated():
    assert dijkstra({'a': [('b', 3)]}, 'a') == {'a': 0, 'b': 3}
    assert dijkstra({'a': []}, 'z') == {'a': math.inf, 'z': 0}


@pytest.mark.parametrize('items', [[2., math.nan, 1.], [math.nan, 1.], [1., math.nan], [math.nan]])
def test_quicksort_rejects_nan_without_dropping_elements(items):
    with pytest.raises(ValueError, match='NaN'):
        quicksort(items)


def test_quicksort_rejects_partially_ordered_incomparable_sets():
    with pytest.raises(ValueError, match='total order'):
        quicksort([{1}, {2}, {3}])


def test_quicksort_rejects_mixed_incomparable_types():
    with pytest.raises(TypeError, match='mutually comparable'):
        quicksort([2, 'bad', 1])


def test_quicksort_keeps_multiplicity_and_original_sequence():
    items = [9, 2, 9, 3, -5, 0, 3]
    original = items.copy()
    assert quicksort(items) == sorted(items)
    assert items == original
    assert quicksort([]) == []
    assert quicksort(["z", "a", "a"]) == ["a", "a", "z"]


def test_dfs_deep_graph_avoids_recursionerror():
    size = 2400
    graph = {i: [i + 1] for i in range(size - 1)}
    assert dfs(graph, 0) == list(range(size))


def test_dfs_preserves_recursive_preorder_with_shared_descendants():
    g = {0: [1, 2], 1: [2, 3], 2: [3, 0], 3: []}
    assert dfs(g, 0) == [0, 1, 2, 3]


def test_bfs_and_topological_unchanged_boundary_contracts():
    assert bfs({}, 1) == []
    assert bfs({'a': ['b', 'b']}, 'a') == ['a', 'b']
    assert topological_sort({}) == []
    assert topological_sort({'a': ['b']}) == ['a', 'b']
    with pytest.raises(ValueError, match='cycle'):
        topological_sort({'a': ['a']})


@pytest.mark.parametrize('n', [-1, -3, 2.5, True])
def test_kruskal_rejects_invalid_vertex_count(n):
    with pytest.raises(ValueError, match='n must'):
        kruskal_mst(n, [])


@pytest.mark.parametrize('edge', [(1, -1, 1), (1, 0, -1), (1, 0, 3), (1, 3, 0), (1, 0, 1.5), (1, True, 1)])
def test_kruskal_rejects_invalid_endpoints(edge):
    with pytest.raises(ValueError, match='endpoints'):
        kruskal_mst(3, [edge])


@pytest.mark.parametrize('weight', [math.nan, math.inf, -math.inf])
def test_kruskal_rejects_nonfinite_weight(weight):
    with pytest.raises(ValueError, match='finite'):
        kruskal_mst(2, [(weight, 0, 1)])


def test_kruskal_empty_graph_rejects_edges_and_supports_negative_weight():
    assert kruskal_mst(0, []) == (0, [])
    assert kruskal_mst(1, [(100, 0, 0)]) == (0, [])
    with pytest.raises(ValueError, match='endpoints'):
        kruskal_mst(0, [(1, 0, 0)])
    total, edges = kruskal_mst(2, [(-3, 0, 1), (10, 0, 1)])
    assert total == -3 and edges == [(-3, 0, 1)]


def test_coin_change_single_use_generator():
    assert coin_change_min((x for x in [1, 3, 4]), 6) == 2
    assert coin_change_min(iter([2, 4]), 3) == -1
    assert coin_change_min((x for x in [1, 2]), 0) == 0


def test_coin_change_nonpositive_denominations_still_ignored():
    assert coin_change_min(iter([0, -1, 2]), 4) == 2
    assert coin_change_min([3, 4], -1) == -1
