"""An indexed sequence with explicit capacity management.

Capacity doubling makes append amortized O(1), while random access is O(1).
A list supplies backing storage, so this models allocation and growth rather
than implementing a memory allocator. Invalid indices raise IndexError;
invalid initial capacity raises ValueError. Allocation errors propagate.
Not synchronized: callers must protect concurrent mutations."""

from __future__ import annotations

import operator
from typing import Generic, Iterator, cast
from ._types import T


class DynamicArray(Generic[T]):
    """Resizable indexed sequence with amortized O(1) append."""

    def __init__(self, capacity: int = 4) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._size = 0
        self._data: list[T | None] = [None] * capacity

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        """Return the number of allocated element slots."""
        return self._capacity

    def _resize(self, new_capacity: int) -> None:
        """Allocate new backing storage and preserve existing elements (O(n))."""
        if new_capacity < self._size:
            raise ValueError("new capacity cannot be smaller than the current size")
        storage: list[T | None] = [None] * new_capacity
        storage[: self._size] = self._data[: self._size]
        self._data = storage
        self._capacity = new_capacity

    def append(self, value: T) -> None:
        """Append one element; double capacity only when storage is full."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = value
        self._size += 1

    def __getitem__(self, index: int) -> T:
        """Read a validated positive or negative index in O(1)."""
        try:
            normalized = operator.index(index)
        except TypeError as exc:
            raise TypeError("array indices must be integers") from exc

        if normalized < 0:
            normalized += self._size
        if not 0 <= normalized < self._size:
            raise IndexError(index)
        return cast(T, self._data[normalized])

    def __iter__(self) -> Iterator[T]:
        for index in range(self._size):
            yield cast(T, self._data[index])
