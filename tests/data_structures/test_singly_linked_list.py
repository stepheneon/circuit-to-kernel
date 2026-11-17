from structures import SinglyLinkedList


def test_prepend_append_iteration_and_length():
    x = SinglyLinkedList()
    x.append(2)
    x.prepend(1)
    x.append(3)
    assert list(x) == [1, 2, 3] and len(x) == 3


def test_remove_head_middle_and_missing():
    x = SinglyLinkedList()
    for v in [1, 2, 3, 2]:
        x.append(v)
    assert x.remove_first(1) is True and list(x) == [2, 3, 2]
    assert x.remove_first(3) is True and list(x) == [2, 2]
    assert x.remove_first(9) is False and list(x) == [2, 2]
    assert len(x) == 2


def test_empty_iteration_and_missing_remove():
    x = SinglyLinkedList()
    assert list(x) == []
    assert x.remove_first(1) is False
