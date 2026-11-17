"""Private storage nodes shared by linked lists and search trees."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Generic
from ._types import T


@dataclass(slots=True)
class _SinglyNode(Generic[T]):
    value: T
    next: _SinglyNode[T] | None = None


@dataclass(slots=True)
class _DoublyNode(Generic[T]):
    value: T
    prev: _DoublyNode[T] | None = None
    next: _DoublyNode[T] | None = None


@dataclass(slots=True)
class _TreeNode(Generic[T]):
    value: T
    left: _TreeNode[T] | None = None
    right: _TreeNode[T] | None = None
    height: int = 1
