"""Day 25: min-heap.

A binary min-heap stored in a list: the smallest element is always at
index 0, and every parent is <= its children. push/pop are O(log n).
Implemented by hand (no heapq) to show the sift-up / sift-down mechanics.
"""


class MinHeap:
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, value):
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty heap")
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._data[parent] <= self._data[i]:
                break
            self._data[parent], self._data[i] = self._data[i], self._data[parent]
            i = parent

    def _sift_down(self, i):
        n = len(self._data)
        while True:
            smallest = i
            left, right = 2 * i + 1, 2 * i + 2
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == i:
                break
            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest


if __name__ == "__main__":
    heap = MinHeap()
    for value in [5, 1, 8, 3, 9, 2, 7]:
        heap.push(value)
    assert heap.peek() == 1
    assert [heap.pop() for _ in range(7)] == [1, 2, 3, 5, 7, 8, 9]
    assert len(heap) == 0
    heap.push(4)
    heap.push(4)  # duplicates are fine
    assert heap.pop() == 4 and heap.pop() == 4
    try:
        heap.pop()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("All tests passed.")
