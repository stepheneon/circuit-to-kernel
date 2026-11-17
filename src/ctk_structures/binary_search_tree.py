"""An unbalanced binary search tree with iterative search/traversal.

Insert and search cost O(h), where height h can reach n for sorted input.
An explicit traversal stack avoids Python recursion-limit failures on
degenerate trees. Duplicate values are ignored; elements must be comparable.
Use AVLTree when a worst-case O(log n) search bound is needed."""

from __future__ import annotations

from typing import Generic
from ._types import T
from ._nodes import _TreeNode


class BinarySearchTree(Generic[T]):
    """Unbalanced search tree. Insert/search O(h), traversal O(n).

    Here h is the tree height, up to O(n) for sorted insertions.
    Duplicate values are ignored; traversal and insertion are iterative.
    """

    def __init__(self) -> None:
        self.root: _TreeNode[T] | None = None
        self._size = 0

    def insert(self, value: T) -> None:
        """Iteratively insert a distinct value in O(tree height) time."""
        if self.root is None:
            self.root = _TreeNode(value)
            self._size = 1
            return

        current = self.root
        while True:
            if value == current.value:
                return
            if value < current.value:
                if current.left is None:
                    current.left = _TreeNode(value)
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = _TreeNode(value)
                    break
                current = current.right
        self._size += 1

    def contains(self, value: T) -> bool:
        """Look up a value in O(tree height) time."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def inorder(self) -> list[T]:
        """Return sorted values using an explicit traversal stack."""
        result: list[T] = []
        stack: list[_TreeNode[T]] = []
        current = self.root
        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.value)
            current = current.right
        return result

    def __len__(self) -> int:
        return self._size
