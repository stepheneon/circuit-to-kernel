"""A bidirectionally linked sequence with constant-time end operations.

Back pointers allow O(1) head removal and simplify maintenance of a tail
pointer, using additional storage per node. Empty pop raises IndexError.
Not synchronized; concurrent mutation needs external locking."""

from __future__ import annotations

from typing import Generic, Iterator
from ._types import T
from ._nodes import _DoublyNode


class DoublyLinkedList(Generic[T]):
    """Doubly linked list supporting O(1) append and removal from the head."""

    def __init__(self) -> None:
        self.head: _DoublyNode[T] | None = None
        self.tail: _DoublyNode[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def append(self, value: T) -> None:
        """Link a new tail node in O(1)."""
        node = _DoublyNode(value=value, prev=self.tail)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def pop_left(self) -> T:
        """Detach the head in O(1), restoring head/tail invariants."""
        if self.head is None:
            raise IndexError("pop from empty doubly linked list")

        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None

        self._size -= 1
        return node.value

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.value
            current = current.next
