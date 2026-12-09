from app.data_structures.queue import Queue


def test_empty_queue():
    q = Queue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.dequeue() is None
    assert q.peek() is None


def test_fifo_order():
    q = Queue()
    q.enqueue('A'); q.enqueue('B'); q.enqueue('C')
    assert q.dequeue() == 'A'
    assert q.dequeue() == 'B'
    assert q.dequeue() == 'C'
    assert q.is_empty() is True


def test_peek_does_not_remove():
    q = Queue()
    q.enqueue('X')
    assert q.peek() == 'X'
    assert q.size() == 1


def test_size_tracking():
    q = Queue()
    q.enqueue(1); q.enqueue(2)
    assert q.size() == 2
    q.dequeue()
    assert q.size() == 1


def test_from_list():
    q = Queue.from_list([1, 2, 3])
    assert q.to_list() == [1, 2, 3]
    assert q.dequeue() == 1
