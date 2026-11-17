from structures import BinarySearchTree


def test_inorder_is_sorted_and_contains_finds_members():
    t = BinarySearchTree()
    values = [5, 3, 7, 2, 4, 6, 8]
    for v in values:
        t.insert(v)
    assert t.inorder() == sorted(values)
    assert all((t.contains(v) for v in values))
    assert not t.contains(99)


def test_duplicate_insert_is_ignored():
    t = BinarySearchTree()
    [t.insert(v) for v in [2, 1, 2, 3, 2]]
    assert t.inorder() == [1, 2, 3]


def test_empty_tree():
    t = BinarySearchTree()
    assert t.inorder() == [] and (not t.contains(1))
