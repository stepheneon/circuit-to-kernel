"""A node-linked sequence with head and tail pointers.

Prepend/append are O(1); search/removal are O(n). An explicit tail avoids
a traversal for append, at the cost of maintaining a second pointer.
The empty-list head/tail invariant is preserved by all mutations.
Not synchronized; concurrent mutation needs external locking."""

from __future__ import annotations

from typing import Generic, Iterator
from ._types import T
from ._nodes import _SinglyNode


class SinglyLinkedList(Generic[T]):
    """Singly linked list with O(1) insertion at either end."""

    def __init__(self) -> None:
        self.head: _SinglyNode[T] | None = None
        self.tail: _SinglyNode[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def prepend(self, value: T) -> None:
        """Insert at head in O(1), maintaining the tail for empty lists."""
        node = _SinglyNode(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def append(self, value: T) -> None:
        """Insert after the tail in O(1)."""
        node = _SinglyNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def remove_first(self, value: T) -> bool:
        """Remove the first matching node in O(n); return False if absent."""
        previous: _SinglyNode[T] | None = None
        current = self.head

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous
                self._size -= 1
                if self._size == 0:
                    self.head = self.tail = None
                return True

            previous, current = current, current.next

        return False

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.value
            current = current.next
