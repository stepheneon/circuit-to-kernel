"""Binary min-heap stored in a contiguous Python list.

Insertion and minimum removal cost O(log n); inspection of a value before
insertion does not alter the heap. Values must obey a consistent total order.
The class does not synchronize concurrent mutations.
"""

from __future__ import annotations

from typing import Generic

from ._types import T


class MinHeap(Generic[T]):
    """Minimum-priority heap with comparison-safe O(log n) updates."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def __len__(self) -> int:
        return len(self._data)

    def push(self, value: T) -> None:
        """Insert a value; a failed comparison leaves the heap unchanged."""
        heap = self._data
        cursor = len(heap)
        moves: list[tuple[int, int]] = []

        # Compute the insertion path before modifying the heap. Custom ordering
        # can raise TypeError, so the comparison path is evaluated before mutation.
        while cursor > 0:
            parent = (cursor - 1) // 2
            if not value < heap[parent]:
                break
            moves.append((cursor, parent))
            cursor = parent

        heap.append(value)
        for child, parent in moves:
            heap[child] = heap[parent]
        heap[cursor] = value

    def pop(self) -> T:
        """Remove the minimum; failed element comparisons preserve the heap."""
        heap = self._data
        if not heap:
            raise IndexError("pop from empty heap")
        if len(heap) == 1:
            return heap.pop()

        minimum = heap[0]
        replacement = heap[-1]
        end = len(heap) - 1
        cursor = 0
        path: list[int] = []

        # Find a valid sift-down path before changing any stored element.
        while (left := cursor * 2 + 1) < end:
            right = left + 1
            smaller = right if right < end and heap[right] < heap[left] else left
            if not heap[smaller] < replacement:
                break
            path.append(smaller)
            cursor = smaller

        cursor = 0
        for child in path:
            heap[cursor] = heap[child]
            cursor = child
        heap[cursor] = replacement
        heap.pop()
        return minimum
