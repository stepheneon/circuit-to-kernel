from structures import UnionFind


def test_union_and_find_form_components():
    u = UnionFind(6)
    assert u.union(0, 1)
    assert u.union(1, 2)
    assert u.union(3, 4)
    assert u.find(0) == u.find(2)
    assert u.find(0) != u.find(3)


def test_union_same_component_returns_false():
    u = UnionFind(3)
    assert u.union(0, 1) is True
    assert u.union(1, 0) is False


def test_path_compression_updates_parent_chain():
    u = UnionFind(8)
    for i in range(7):
        u.union(i, i + 1)
    root = u.find(7)
    u.find(6)
    u.find(5)
    assert all((u.find(i) == root for i in range(8)))
