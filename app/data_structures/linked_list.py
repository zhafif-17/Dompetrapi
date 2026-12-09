class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def append(self, data):
        """Menambahkan node baru di akhir list. O(1)."""
        node = Node(data)
        if self.is_empty():
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self._size += 1
        return node

    def insert_at(self, index, data):
        """Menyisipkan data pada posisi index (0-based). O(n)."""
        if index <= 0 or self.is_empty():
            node = Node(data)
            if self.is_empty():
                self.head = node
                self.tail = node
            else:
                node.next = self.head
                self.head.prev = node
                self.head = node
            self._size += 1
            return node

        current = self.head
        position = 0
        while current.next is not None and position < index - 1:
            current = current.next
            position += 1

        node = Node(data)
        node.next = current.next
        node.prev = current
        if current.next is not None:
            current.next.prev = node
        else:
            self.tail = node
        current.next = node
        self._size += 1
        return node

    def delete(self, match_func):
        """Menghapus node pertama yang cocok dengan match_func(data)->bool. O(n)."""
        current = self.head
        while current is not None:
            if match_func(current.data):
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, match_func):
        """Mencari node pertama yang cocok dengan match_func. O(n)."""
        current = self.head
        while current is not None:
            if match_func(current.data):
                return current.data
            current = current.next
        return None

    def traverse_forward(self):
        """Traversal head -> tail, mengembalikan list data. O(n)."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def traverse_backward(self):
        """Traversal tail -> head, mengembalikan list data. O(n)."""
        result = []
        current = self.tail
        while current is not None:
            result.append(current.data)
            current = current.prev
        return result

    def clear(self):
        self.head = None
        self.tail = None
        self._size = 0

    @classmethod
    def from_list(cls, items):
        """Membangun kembali Doubly Linked List dari data MySQL (list hasil query)."""
        dll = cls()
        for item in items:
            dll.append(item)
        return dll
