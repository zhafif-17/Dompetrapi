from app.data_structures.linked_list import DoublyLinkedList


def test_empty_list():
    dll = DoublyLinkedList()
    assert dll.is_empty() is True
    assert dll.size() == 0
    assert dll.traverse_forward() == []


def test_append_and_forward_traversal():
    dll = DoublyLinkedList()
    dll.append(1); dll.append(2); dll.append(3)
    assert dll.traverse_forward() == [1, 2, 3]
    assert dll.size() == 3


def test_backward_traversal():
    dll = DoublyLinkedList()
    for i in [1, 2, 3]:
        dll.append(i)
    assert dll.traverse_backward() == [3, 2, 1]


def test_insert_at_beginning():
    dll = DoublyLinkedList()
    dll.append(2); dll.append(3)
    dll.insert_at(0, 1)
    assert dll.traverse_forward() == [1, 2, 3]


def test_insert_at_middle():
    dll = DoublyLinkedList()
    dll.append(1); dll.append(3)
    dll.insert_at(1, 2)
    assert dll.traverse_forward() == [1, 2, 3]


def test_delete_existing():
    dll = DoublyLinkedList()
    for i in [1, 2, 3]:
        dll.append(i)
    assert dll.delete(lambda x: x == 2) is True
    assert dll.traverse_forward() == [1, 3]


def test_delete_non_existing():
    dll = DoublyLinkedList()
    dll.append(1)
    assert dll.delete(lambda x: x == 99) is False


def test_find():
    dll = DoublyLinkedList()
    dll.append({'id': 1}); dll.append({'id': 2})
    assert dll.find(lambda x: x['id'] == 2) == {'id': 2}


def test_delete_head_and_tail():
    dll = DoublyLinkedList()
    dll.append(1)
    dll.delete(lambda x: x == 1)
    assert dll.is_empty() is True
    assert dll.head is None and dll.tail is None
