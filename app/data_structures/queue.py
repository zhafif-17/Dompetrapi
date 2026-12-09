class _QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        return self._front is None

    def size(self):
        return self._size

    def enqueue(self, data):
        """Menambahkan elemen baru di belakang antrian. O(1)."""
        node = _QueueNode(data)
        if self.is_empty():
            self._front = node
            self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self):
        """Mengambil sekaligus menghapus elemen paling depan (FIFO). O(1)."""
        if self.is_empty():
            return None
        node = self._front
        self._front = node.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return node.data

    def peek(self):
        """Melihat elemen terdepan tanpa menghapusnya (Front). O(1)."""
        if self.is_empty():
            return None
        return self._front.data

    def to_list(self):
        """Representasi antrian dari depan ke belakang untuk ditampilkan di UI."""
        result = []
        current = self._front
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    @classmethod
    def from_list(cls, items):
        """Membangun queue dari list hasil query MySQL, urutan dipertahankan
        (item pertama di list akan menjadi front/elemen paling depan)."""
        q = cls()
        for item in items:
            q.enqueue(item)
        return q
