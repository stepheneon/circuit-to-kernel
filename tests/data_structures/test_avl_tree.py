from structures import AVLTree


def _check(node):
    """Recompute subtree heights and verify AVL and search-order invariants."""
    if node is None:
        return 0
    lh = _check(node.left)
    rh = _check(node.right)
    assert abs(lh - rh) <= 1
    assert node.height == 1 + max(lh, rh)
    if node.left:
        assert node.left.value < node.value
    if node.right:
        assert node.right.value > node.value
    return node.height


def test_all_four_rotation_patterns_balance():
    for values in ([3, 2, 1], [1, 2, 3], [3, 1, 2], [1, 3, 2]):
        t = AVLTree()
        for value in values:
            t.insert(value)
        assert t.inorder() == [1, 2, 3]
        _check(t.root)


def test_long_sequence_preserves_bst_order_and_balance():
    t = AVLTree()
    values = list(range(1, 80))
    for v in values:
        t.insert(v)
    assert t.inorder() == values
    _check(t.root)


def test_duplicates_do_not_change_set_of_values():
    t = AVLTree()
    for value in [2, 1, 3, 2, 2]:
        t.insert(value)
    assert t.inorder() == [1, 2, 3]
    _check(t.root)
