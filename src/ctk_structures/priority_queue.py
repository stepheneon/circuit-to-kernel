"""A stable heap-backed priority queue.

Push/pop are O(log n). Sequence numbers break equal-priority ties without
comparing payload values; priorities themselves must be orderable.
Empty removal raises IndexError. External locking is needed for concurrency."""

from __future__ import annotations

import heapq
from itertools import count
from typing import Generic
from ._types import T


class PriorityQueue(Generic[T]):
    """Stable min-priority queue; equal priorities preserve insertion order."""

    def __init__(self) -> None:
        self._heap: list[tuple[int, int, T]] = []
        self._sequence = count()

    def push(self, priority: int, item: T) -> None:
        """Push a priority and insertion sequence to guarantee stable ties."""
        heapq.heappush(self._heap, (priority, next(self._sequence), item))

    def pop(self) -> T:
        """Return the lowest-priority item; fail on an empty queue."""
        if not self._heap:
            raise IndexError("pop from empty priority queue")
        return heapq.heappop(self._heap)[2]

    def __len__(self) -> int:
        return len(self._heap)
