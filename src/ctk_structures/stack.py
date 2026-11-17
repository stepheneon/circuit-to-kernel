"""A last-in-first-out collection backed by Python's list.

Push/pop/peek are amortized O(1). The dynamic backing array favors cache
locality. Empty pop or peek raises IndexError. No internal synchronization."""

from __future__ import annotations

from typing import Generic
from ._types import T


class Stack(Generic[T]):
    """Last-in, first-out collection backed by a dynamic array."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def push(self, value: T) -> None:
        """Push onto the last-in-first-out sequence."""
        self._data.append(value)

    def pop(self) -> T:
        """Remove the most recently pushed item or raise IndexError."""
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> T:
        """Read the most recent item without removing it."""
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def __len__(self) -> int:
        return len(self._data)
