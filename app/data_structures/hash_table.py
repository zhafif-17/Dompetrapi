_MISSING = object()


class _Entry:
    __slots__ = ('key', 'value', 'next')

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    def __init__(self, capacity=16):
        self._capacity = max(1, capacity)
        self._buckets = [None] * self._capacity
        self._count = 0

    def _hash(self, key):
        return hash(key) % self._capacity

    def _resize(self):
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [None] * self._capacity
        self._count = 0
        for head in old_buckets:
            entry = head
            while entry is not None:
                self.insert(entry.key, entry.value)
                entry = entry.next

    def insert(self, key, value):
        if self._count >= self._capacity * 0.75:
            self._resize()

        index = self._hash(key)
        entry = self._buckets[index]

        while entry is not None:
            if entry.key == key:
                entry.value = value  # overwrite (sekaligus berfungsi sebagai update)
                return
            entry = entry.next

        # Collision ditangani dengan Separate Chaining: entry baru
        # disisipkan di depan chain milik bucket tersebut.
        new_entry = _Entry(key, value)
        new_entry.next = self._buckets[index]
        self._buckets[index] = new_entry
        self._count += 1

    def get(self, key, default=None):
        index = self._hash(key)
        entry = self._buckets[index]
        while entry is not None:
            if entry.key == key:
                return entry.value
            entry = entry.next
        return default

    def update(self, key, value):
        self.insert(key, value)

    def delete(self, key):
        index = self._hash(key)
        entry = self._buckets[index]
        prev = None
        while entry is not None:
            if entry.key == key:
                if prev is None:
                    self._buckets[index] = entry.next
                else:
                    prev.next = entry.next
                self._count -= 1
                return True
            prev = entry
            entry = entry.next
        return False

    def contains(self, key):
        return self.get(key, _MISSING) is not _MISSING

    def keys(self):
        result = []
        for head in self._buckets:
            entry = head
            while entry is not None:
                result.append(entry.key)
                entry = entry.next
        return result

    def items(self):
        result = []
        for head in self._buckets:
            entry = head
            while entry is not None:
                result.append((entry.key, entry.value))
                entry = entry.next
        return result

    def size(self):
        return self._count

    def bucket_snapshot(self):
        snapshot = []
        for i, head in enumerate(self._buckets):
            chain = []
            entry = head
            while entry is not None:
                chain.append((entry.key, entry.value))
                entry = entry.next
            snapshot.append({'index': i, 'chain': chain})
        return snapshot
