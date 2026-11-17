"""A height-balanced binary search tree using AVL rotations.

Insertion and lookup-path work are O(log n); inorder traversal is O(n).
Cached heights and at most local rotations maintain the AVL invariant,
trading more updates for a logarithmic height bound. Recursive insertion
has O(log n) stack depth; inputs must have a consistent total order."""

from __future__ import annotations

from typing import Generic
from ._types import T
from ._nodes import _TreeNode


class AVLTree(Generic[T]):
    """AVL search tree with O(log n) insertion and O(n) sorted traversal."""

    def __init__(self) -> None:
        self.root: _TreeNode[T] | None = None
        self._size = 0

    @staticmethod
    def _height(node: _TreeNode[T] | None) -> int:
        """Return the cached subtree height, treating an empty child as zero."""
        return node.height if node is not None else 0

    def _update_height(self, node: _TreeNode[T]) -> None:
        """Refresh the cached height after changing a subtree."""
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node: _TreeNode[T]) -> int:
        """Compare left and right subtree heights."""
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, root: _TreeNode[T]) -> _TreeNode[T]:
        """Restore local AVL balance around a left-heavy subtree."""
        pivot = root.left
        if pivot is None:
            raise RuntimeError("right rotation requires a left child")
        root.left = pivot.right
        pivot.right = root
        self._update_height(root)
        self._update_height(pivot)
        return pivot

    def _rotate_left(self, root: _TreeNode[T]) -> _TreeNode[T]:
        """Restore local AVL balance around a right-heavy subtree."""
        pivot = root.right
        if pivot is None:
            raise RuntimeError("left rotation requires a right child")
        root.right = pivot.left
        pivot.left = root
        self._update_height(root)
        self._update_height(pivot)
        return pivot

    def insert(self, value: T) -> None:
        """Insert a distinct key and rebalance on the search path."""
        inserted = False

        def add(node: _TreeNode[T] | None) -> _TreeNode[T]:
            """Insert into the subtree and restore its AVL balance."""
            nonlocal inserted
            if node is None:
                inserted = True
                return _TreeNode(value)
            if value < node.value:
                node.left = add(node.left)
            elif value > node.value:
                node.right = add(node.right)
            else:
                return node

            self._update_height(node)
            balance = self._balance_factor(node)

            if balance > 1:
                if node.left is not None and value > node.left.value:
                    node.left = self._rotate_left(node.left)
                return self._rotate_right(node)

            if balance < -1:
                if node.right is not None and value < node.right.value:
                    node.right = self._rotate_right(node.right)
                return self._rotate_left(node)

            return node

        self.root = add(self.root)
        if inserted:
            self._size += 1

    def inorder(self) -> list[T]:
        """Return sorted values by visiting left, node, then right."""
        result: list[T] = []

        def visit(node: _TreeNode[T] | None) -> None:
            """Append the subtree values in ascending order."""
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

    def __len__(self) -> int:
        return self._size
