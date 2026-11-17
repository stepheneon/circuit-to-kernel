"""Public interfaces for 13 independent data-structure modules."""
from .dynamic_array import DynamicArray
from .singly_linked_list import SinglyLinkedList
from .doubly_linked_list import DoublyLinkedList
from .stack import Stack
from .queue import Queue
from .deque import Deque
from .hash_table import HashTable
from .binary_search_tree import BinarySearchTree
from .avl_tree import AVLTree
from .min_heap import MinHeap
from .priority_queue import PriorityQueue
from .graph import Graph
from .union_find import UnionFind

__all__ = [
    "DynamicArray", "SinglyLinkedList", "DoublyLinkedList", "Stack", "Queue",
    "Deque", "HashTable", "BinarySearchTree", "AVLTree", "MinHeap",
    "PriorityQueue", "Graph", "UnionFind",
]
