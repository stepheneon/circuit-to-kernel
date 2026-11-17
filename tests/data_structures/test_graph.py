from structures import Graph


def test_undirected_edge_adds_both_directions_and_vertices():
    g = Graph()
    g.add_edge('a', 'b')
    g.add_edge('a', 'c')
    assert g.adj['a'] == ['b', 'c']
    assert g.adj['b'] == ['a']
    assert g.adj['c'] == ['a']


def test_directed_edge_adds_only_requested_direction():
    g = Graph()
    g.add_edge(1, 2, undirected=False)
    assert g.adj[1] == [2] and g.adj[2] == []


def test_repeated_edges_are_explicitly_preserved():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(1, 2)
    assert g.adj[1] == [2, 2] and g.adj[2] == [1, 1]
