"""A separate-chaining hash table with automatic growth.

Expected lookup/update is O(1) at bounded load factor; adversarial hash
collisions can make an operation O(n). Updating a key preserves the existing
key object. Keys must have stable hash/equality behavior. Missing keys raise
KeyError. Input capacity is validated; rehash allocations can fail.
Concurrent mutations require external synchronization."""

from __future__ import annotations

from typing import Generic
from ._types import K, V


class HashTable(Generic[K, V]):
    """Separate-chaining map with expected O(1) lookup/update.

    Untrusted or heavily colliding hashes can produce O(n) operations.
    Capacity grows when the load factor exceeds 0.75.
    """

    _MAX_LOAD_FACTOR = 0.75

    def __init__(self, buckets: int = 8) -> None:
        if isinstance(buckets, bool) or not isinstance(buckets, int) or buckets < 1:
            raise ValueError("buckets must be a positive integer (>= 1)")
        self._buckets: list[list[tuple[K, V]]] = [[] for _ in range(buckets)]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _index(self, key: K) -> int:
        """Map a key to its bucket using the current table capacity."""
        return hash(key) % len(self._buckets)

    def put(self, key: K, value: V) -> None:
        """Insert/update an entry; stage rehashing before publishing new storage.

        Average-case O(1), with occasional O(n) resizing. If hashing an
        existing key fails during growth, the original table remains intact.
        """
        bucket = self._buckets[self._index(key)]
        for index, (stored_key, _) in enumerate(bucket):
            if stored_key == key:
                bucket[index] = (stored_key, value)
                return

        if (self._size + 1) / len(self._buckets) <= self._MAX_LOAD_FACTOR:
            bucket.append((key, value))
            self._size += 1
            return

        new_capacity = len(self._buckets) * 2
        replacement: list[list[tuple[K, V]]] = [[] for _ in range(new_capacity)]
        for old_bucket in self._buckets:
            for old_key, old_value in old_bucket:
                replacement[hash(old_key) % new_capacity].append(
                    (old_key, old_value)
                )
        replacement[hash(key) % new_capacity].append((key, value))
        self._buckets = replacement
        self._size += 1

    def get(self, key: K) -> V:
        """Return the mapped value, or raise KeyError when missing."""
        for stored_key, value in self._buckets[self._index(key)]:
            if stored_key == key:
                return value
        raise KeyError(key)

