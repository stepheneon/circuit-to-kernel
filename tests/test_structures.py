from structures import (
    DynamicArray,
    SinglyLinkedList,
    DoublyLinkedList,
    Stack,
    Queue,
    Deque,
    HashTable,
    BinarySearchTree,
    AVLTree,
    MinHeap,
    PriorityQueue,
    Graph,
    UnionFind,
)


def test_dynamic_array_resize():
    a = DynamicArray(2)
    for i in range(10):
        a.append(i)
    assert list(a) == list(range(10)) and a.capacity >= 10


def test_linked_lists():
    s = SinglyLinkedList()
    s.append(2)
    s.prepend(1)
    s.append(3)
    assert list(s) == [1, 2, 3]
    assert s.remove_first(2)
    assert list(s) == [1, 3]
    d = DoublyLinkedList()
    d.append('a')
    d.append('b')
    assert d.pop_left() == 'a'
    assert list(d) == ['b']


def test_stack_queue_deque():
    st = Stack()
    st.push(1)
    st.push(2)
    assert st.pop() == 2
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1
    d = Deque()
    d.append(2)
    d.appendleft(1)
    assert d.popleft() == 1 and d.pop() == 2


def test_hash_table():
    h = HashTable(2)
    for i in range(30):
        h.put(f'k{i}', i)
    assert h.get('k17') == 17 and len(h) == 30
    h.put('k17', 99)
    assert h.get('k17') == 99 and len(h) == 30


def test_trees():
    bst = BinarySearchTree()
    avl = AVLTree()
    for x in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(x)
        avl.insert(x)
    assert bst.contains(4) and (not bst.contains(9))
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]
    assert avl.inorder() == [2, 3, 4, 5, 6, 7, 8]


def test_heap_priority_queue_union_find():
    h = MinHeap()
    for x in [5, 1, 4, 2]:
        h.push(x)
    assert [h.pop() for _ in range(4)] == [1, 2, 4, 5]
    p = PriorityQueue()
    p.push(5, 'low')
    p.push(1, 'high')
    assert p.pop() == 'high'
    u = UnionFind(4)
    assert u.union(0, 1)
    assert u.union(2, 3)
    assert u.union(1, 2)
    assert u.find(0) == u.find(3)
