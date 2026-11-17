"""Edge-case tests for the individually exposed algorithm modules."""

import math

import pytest
from algorithms import (
    coin_change_min,
    dfs,
    dijkstra,
    kruskal_mst,
    quicksort,
)


def test_dijkstra_handles_mixed_vertex_labels_with_equal_distances():
    graph = {0: [("x", 1), (2, 1)], "x": [], 2: []}
    assert dijkstra(graph, 0) == {0: 0, "x": 1, 2: 1}


def test_dijkstra_rejects_negative_and_nan_weights_even_when_unreachable():
    for weight in (-2, math.nan):
        with pytest.raises(ValueError):
            dijkstra({"a": [], "b": [("c", weight)], "c": []}, "a")


def test_quicksort_rejects_values_without_a_total_order():
    with pytest.raises(ValueError, match="NaN"):
        quicksort([1, math.nan, 2])
    with pytest.raises(ValueError, match="total order"):
        quicksort([{1}, {2}, {3}])
    assert quicksort([3, 1, 2, 3]) == [1, 2, 3, 3]


def test_dfs_handles_a_long_chain_without_recursion():
    graph = {vertex: [vertex + 1] for vertex in range(1599)}
    assert dfs(graph, 0) == list(range(1600))


def test_kruskal_validates_endpoints_and_builds_a_minimum_spanning_tree():
    with pytest.raises(ValueError, match="endpoints"):
        kruskal_mst(3, [(1, -1, 1), (2, 0, 1)])
    assert kruskal_mst(2, [(-1, 0, 1)])[0] == -1


def test_coin_change_accepts_one_shot_iterables():
    assert coin_change_min((coin for coin in [1, 3, 4]), 6) == 2
