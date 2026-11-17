"""Compatibility entry point for the data-structure public API.

Implementations are organized by responsibility in ctk_structures/.
"""
from ctk_structures import (
    AVLTree,
    BinarySearchTree,
    Deque,
    DoublyLinkedList,
    DynamicArray,
    Graph,
    HashTable,
    MinHeap,
    PriorityQueue,
    Queue,
    SinglyLinkedList,
    Stack,
    UnionFind,
)

__all__ = [
    "DynamicArray", "SinglyLinkedList", "DoublyLinkedList", "Stack", "Queue",
    "Deque", "HashTable", "BinarySearchTree", "AVLTree", "MinHeap",
    "PriorityQueue", "Graph", "UnionFind",
]
