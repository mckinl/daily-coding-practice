"""Day 11: queue（队列）.

A FIFO queue built from two stacks. Values are pushed onto the
in-stack; when the out-stack is empty it is refilled by popping
everything off the in-stack, which reverses the order so the oldest
value comes out first.
"""


class Queue:
    """First-in-first-out queue implemented with two stacks."""

    def __init__(self):
        self._in = []
        self._out = []

    def enqueue(self, value):
        self._in.append(value)

    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("dequeue from empty queue")
        return self._out.pop()

    def peek(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("peek at empty queue")
        return self._out[-1]

    def is_empty(self):
        return not self._in and not self._out

    def __len__(self):
        return len(self._in) + len(self._out)


# --- 自测 ---
q = Queue()
assert q.is_empty() is True
assert len(q) == 0
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
assert len(q) == 3
assert q.peek() == 1
assert q.dequeue() == 1
assert q.dequeue() == 2
q.enqueue(4)
assert q.dequeue() == 3
assert q.dequeue() == 4
assert q.is_empty() is True
try:
    q.dequeue()
except IndexError:
    pass
else:
    raise AssertionError("dequeue from empty queue should raise IndexError")


if __name__ == "__main__":
    demo = Queue()
    for v in [10, 20, 30]:
        demo.enqueue(v)
    print(demo.dequeue(), demo.dequeue(), demo.dequeue())
