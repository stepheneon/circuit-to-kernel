"""A double-ended sequence with constant-time end operations.

collections.deque avoids O(n) front shifts associated with list.pop(0).
Empty removals raise IndexError; this collection is not a concurrent queue."""

from __future__ import annotations

from collections import deque
from typing import Generic
from ._types import T


class Deque(Generic[T]):
    """Double-ended queue with O(1) append and removal at both ends."""

    def __init__(self) -> None:
        self._data: deque[T] = deque()

    def append(self, value: T) -> None:
        """Append at the right end in amortized O(1)."""
        self._data.append(value)

    def appendleft(self, value: T) -> None:
        """Append at the left end in amortized O(1)."""
        self._data.appendleft(value)

    def pop(self) -> T:
        """Remove from the right end or raise IndexError."""
        if not self._data:
            raise IndexError("pop from empty deque")
        return self._data.pop()

    def popleft(self) -> T:
        """Remove from the left end or raise IndexError."""
        if not self._data:
            raise IndexError("pop from empty deque")
        return self._data.popleft()

    def __len__(self) -> int:
        return len(self._data)
