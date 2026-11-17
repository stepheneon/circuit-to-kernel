import pytest
from algorithms import kruskal_mst


def test_returns_minimum_total_and_n_minus_one_edges():
    edges = [(1, 0, 1), (4, 0, 2), (2, 1, 2), (5, 1, 3), (3, 2, 3)]
    total, chosen = kruskal_mst(4, edges)
    assert total == 6 and len(chosen) == 3


def test_single_and_empty_graphs():
    assert kruskal_mst(0, []) == (0, [])
    assert kruskal_mst(1, []) == (0, [])


def test_disconnected_graph_raises():
    with pytest.raises(ValueError):
        kruskal_mst(4, [(1, 0, 1), (1, 2, 3)])
