"""Contract, invariant and model-based checks for the data-structure APIs."""

from collections import deque
import heapq
import random

import pytest
from structures import (
    AVLTree, BinarySearchTree, Deque, DoublyLinkedList, DynamicArray,
    Graph, HashTable, MinHeap, PriorityQueue, Queue, SinglyLinkedList,
    Stack, UnionFind,
)


def test_dynamic_array_growth_negative_indices_and_iteration():
    values = DynamicArray(1)
    for item in range(300):
        values.append(item)
    assert len(values) == 300
    assert values.capacity >= 300
    assert list(values) == list(range(300))
    assert values[-1] == 299
    assert values[-300] == 0
    for index in (-301, 300):
        with pytest.raises(IndexError):
            _ = values[index]
    with pytest.raises(TypeError):
        _ = values[1.2]


def test_singly_linked_list_remove_head_tail_and_last_node():
    items = SinglyLinkedList()
    assert not items.remove_first(1)
    items.prepend(2)
    items.prepend(1)
    items.append(3)
    assert list(items) == [1, 2, 3]
    assert items.remove_first(1)
    assert items.remove_first(3)
    assert items.remove_first(2)
    assert not items.remove_first(2)
    assert len(items) == 0
    assert items.head is None and items.tail is None
    items.append(9)
    assert list(items) == [9]


def test_doubly_linked_list_head_tail_invariants():
    items = DoublyLinkedList()
    for value in (1, 2, 3, 4):
        items.append(value)
    node = items.head
    previous = None
    while node is not None:
        assert node.prev is previous
        previous, node = node, node.next
    assert previous is items.tail
    assert [items.pop_left() for _ in range(4)] == [1, 2, 3, 4]
    assert (items.head, items.tail, len(items)) == (None, None, 0)
    with pytest.raises(IndexError):
        items.pop_left()


def test_stack_matches_python_list_random_trace():
    rng = random.Random(111)
    stack = Stack()
    reference = []
    for _ in range(250):
        if not reference or rng.random() < 0.7:
            item = rng.randint(-999, 999)
            stack.push(item)
            reference.append(item)
        else:
            assert stack.peek() == reference[-1]
            assert stack.pop() == reference.pop()
        assert len(stack) == len(reference)
    for _ in range(len(reference)):
        assert stack.pop() == reference.pop()
    with pytest.raises(IndexError):
        stack.peek()
    with pytest.raises(IndexError):
        stack.pop()


def test_queue_matches_deque_random_trace():
    rng = random.Random(112)
    queue = Queue()
    reference = deque()
    for _ in range(250):
        if not reference or rng.random() < 0.65:
            item = rng.randint(-200, 200)
            queue.enqueue(item)
            reference.append(item)
        else:
            assert queue.dequeue() == reference.popleft()
        assert len(queue) == len(reference)
    while reference:
        assert queue.dequeue() == reference.popleft()
    with pytest.raises(IndexError):
        queue.dequeue()


def test_deque_matches_standard_deque_random_trace():
    rng = random.Random(113)
    items = Deque()
    reference = deque()
    for _ in range(250):
        action = rng.randrange(4)
        if action in (0, 1) or not reference:
            value = rng.randint(-100, 100)
            if action == 0:
                items.append(value)
                reference.append(value)
            else:
                items.appendleft(value)
                reference.appendleft(value)
        elif action == 2:
            assert items.pop() == reference.pop()
        else:
            assert items.popleft() == reference.popleft()
        assert len(items) == len(reference)
    while reference:
        assert items.popleft() == reference.popleft()
    with pytest.raises(IndexError):
        items.pop()
    with pytest.raises(IndexError):
        items.popleft()


class SameHash:

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return isinstance(other, SameHash) and self.value == other.value


def test_hash_table_collisions_rehash_and_original_key_identity():
    table = HashTable(1)
    keys = [SameHash(i) for i in range(100)]
    for i, key in enumerate(keys):
        table.put(key, i)
    assert len(table) == 100
    assert len(table._buckets) > 1
    for i in range(100):
        table.put(SameHash(i), -i)
    assert len(table) == 100
    assert all(table.get(key) == -i for i, key in enumerate(keys))
    assert all(bucket_key is keys[bucket_key.value]
               for bucket in table._buckets for bucket_key, _ in bucket)
    with pytest.raises(KeyError):
        table.get(SameHash(999))


def test_bst_sorted_insertions_work_beyond_recursion_limit():
    tree = BinarySearchTree()
    for value in range(1800):
        tree.insert(value)
    assert len(tree) == 1800
    assert tree.inorder() == list(range(1800))
    assert tree.contains(1799)
    assert not tree.contains(1800)
    tree.insert(1799)
    assert len(tree) == 1800


def test_avl_height_balance_and_duplicate_handling():
    for seed in range(5):
        rng = random.Random(seed)
        values = list(range(180))
        rng.shuffle(values)
        tree = AVLTree()
        for value in values + values[:30]:
            tree.insert(value)
        assert tree.inorder() == list(range(180))
        assert len(tree) == 180

        def validate(node):
            if node is None:
                return 0
            left_height = validate(node.left)
            right_height = validate(node.right)
            assert abs(left_height - right_height) <= 1
            assert node.height == max(left_height, right_height) + 1
            if node.left:
                assert node.left.value < node.value
            if node.right:
                assert node.right.value > node.value
            return node.height

        validate(tree.root)


def test_min_heap_random_trace_matches_heapq():
    rng = random.Random(114)
    mine = MinHeap()
    reference = []
    for _ in range(350):
        if not reference or rng.random() < 0.7:
            value = rng.randint(-300, 300)
            mine.push(value)
            heapq.heappush(reference, value)
        else:
            assert mine.pop() == heapq.heappop(reference)
        assert len(mine) == len(reference)
    while reference:
        assert mine.pop() == heapq.heappop(reference)
    with pytest.raises(IndexError):
        mine.pop()


def test_min_heap_needs_only_less_than_ordering():
    class OrderedItem:
        def __init__(self, priority):
            self.priority = priority

        def __lt__(self, other):
            return self.priority < other.priority

    items = [OrderedItem(value) for value in (5, 1, 4, 2, 3)]
    heap = MinHeap()
    for item in items:
        heap.push(item)
    assert [heap.pop().priority for _ in items] == [1, 2, 3, 4, 5]


def test_stable_priority_queue_with_unorderable_payloads():
    queue = PriorityQueue()
    entries = [(2, {'a': 1}), (-1, {'b': 1}), (2, [1]), (0, {'c': 1})]
    for priority, payload in entries:
        queue.push(priority, payload)
    assert [queue.pop() for _ in entries] == [entries[1][1], entries[3][1],
                                              entries[0][1], entries[2][1]]
    with pytest.raises(IndexError):
        queue.pop()


def test_graph_directed_undirected_self_loops_and_parallel_edges():
    graph = Graph()
    graph.add_edge('a', 'b')
    graph.add_edge('a', 'b')
    graph.add_edge('b', 'c', undirected=False)
    graph.add_edge('x', 'x')
    assert graph.adj['a'] == ['b', 'b']
    assert graph.adj['b'] == ['a', 'a', 'c']
    assert graph.adj['c'] == []
    assert graph.adj['x'] == ['x', 'x']


def test_union_find_partition_and_validation_random_trace():
    size = 90
    sets = UnionFind(size)
    model = list(range(size))
    rng = random.Random(115)
    for _ in range(380):
        first, second = rng.randrange(size), rng.randrange(size)
        was_connected = model[first] == model[second]
        assert sets.union(first, second) is (not was_connected)
        if not was_connected:
            old = model[second]
            new = model[first]
            model = [new if value == old else value for value in model]
        assert sets.component_count == len(set(model))
    for first in range(size):
        for second in range(size):
            assert (sets.find(first) == sets.find(second)) is (model[first] == model[second])
    with pytest.raises(IndexError):
        sets.find(-1)
    with pytest.raises(TypeError):
        sets.find(True)
