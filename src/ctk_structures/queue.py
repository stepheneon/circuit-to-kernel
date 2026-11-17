"""A FIFO queue backed by collections.deque.

Both end operations are O(1) (no O(n) shift on dequeue). Empty dequeue
raises IndexError. This wrapper does not provide thread synchronization."""

from __future__ import annotations

from collections import deque
from typing import Generic
from ._types import T


class Queue(Generic[T]):
    """First-in, first-out collection with constant-time end operations."""

    def __init__(self) -> None:
        self._data: deque[T] = deque()

    def enqueue(self, value: T) -> None:
        """Append to the right end in amortized O(1)."""
        self._data.append(value)

    def dequeue(self) -> T:
        """Remove from the left end in amortized O(1)."""
        if not self._data:
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()

    def __len__(self) -> int:
        return len(self._data)
