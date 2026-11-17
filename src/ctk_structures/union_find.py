"""A disjoint-set forest with path compression and union by rank.

For m operations on n elements, amortized cost is O(alpha(n)) per operation.
Nodes are identified by integers in [0, n). Invalid indices raise
TypeError/IndexError, and negative sizes raise ValueError. Paths are
compressed iteratively to avoid recursion. Not thread-safe."""

from __future__ import annotations


class UnionFind:
    """Disjoint-set structure with path compression and union by rank."""

    def __init__(self, size: int) -> None:
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise ValueError("size must be a non-negative integer")
        self.parent = list(range(size))
        self.rank = [0] * size
        self.component_count = size

    def _validate_index(self, value: int) -> None:
        """Reject values outside the disjoint-set index range."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("element index must be an integer")
        if not 0 <= value < len(self.parent):
            raise IndexError(value)

    def find(self, value: int) -> int:
        """Locate the root and compress traversed parent links."""
        self._validate_index(value)
        root = value
        while self.parent[root] != root:
            root = self.parent[root]

        while self.parent[value] != value:
            parent = self.parent[value]
            self.parent[value] = root
            value = parent

        return root

    def union(self, first: int, second: int) -> bool:
        """Merge two distinct roots by rank; return False if already connected."""
        root_first = self.find(first)
        root_second = self.find(second)
        if root_first == root_second:
            return False

        if self.rank[root_first] < self.rank[root_second]:
            root_first, root_second = root_second, root_first

        self.parent[root_second] = root_first
        if self.rank[root_first] == self.rank[root_second]:
            self.rank[root_first] += 1

        self.component_count -= 1
        return True
