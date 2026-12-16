"""Day 16: a small hash table with separate chaining."""


class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1

    def get(self, key, default=None):
        for k, v in self.buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def delete(self, key):
        bucket = self.buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def __contains__(self, key):
        return any(k == key for k, _ in self.buckets[self._index(key)])

    def __len__(self):
        return self.size


if __name__ == "__main__":
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)  # update, not a new entry
    assert table.get("apple") == 4
    assert table.get("banana") == 5
    assert table.get("cherry") is None
    assert table.get("cherry", 0) == 0
    assert "apple" in table and "cherry" not in table
    assert len(table) == 2
    assert table.delete("banana") is True
    assert table.delete("banana") is False
    assert len(table) == 1
    # Many keys force collisions into the same buckets.
    for i in range(50):
        table.put(f"key-{i}", i)
    assert all(table.get(f"key-{i}") == i for i in range(50))
    print("hash table OK, size =", len(table))
