import pytest
from algorithms import topological_sort


def test_valid_order_respects_every_edge():
    g = {'compile': ['link'], 'test': ['package'], 'link': ['package'], 'package': []}
    order = topological_sort(g)
    pos = {v: i for i, v in enumerate(order)}
    assert set(order) == set(g)
    assert all((pos[u] < pos[v] for u, vs in g.items() for v in vs))


def test_neighbor_only_vertex_is_included():
    order = topological_sort({0: [1]})
    assert order == [0, 1]


def test_cycle_raises():
    with pytest.raises(ValueError):
        topological_sort({0: [1], 1: [0]})
