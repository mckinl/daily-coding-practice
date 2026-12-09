"""Day 9: linked list（链表）.

A minimal singly linked list: append values, find a value, and
reverse the list in place by rewiring the next pointers.
"""


class Node:
    """One link in the list."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    """Singly linked list with append, find, and in-place reverse."""

    def __init__(self):
        self.head = None

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = node

    def find(self, value):
        """Return the first node holding `value`, or None."""
        cur = self.head
        while cur is not None:
            if cur.value == value:
                return cur
            cur = cur.next
        return None

    def reverse(self):
        """Reverse the list in place."""
        prev = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    def to_list(self):
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out


# --- 自测 ---
ll = LinkedList()
assert ll.to_list() == []
ll.append(1)
ll.append(2)
ll.append(3)
assert ll.to_list() == [1, 2, 3]
assert ll.find(2).value == 2
assert ll.find(99) is None
ll.reverse()
assert ll.to_list() == [3, 2, 1]
ll.reverse()
assert ll.to_list() == [1, 2, 3]


if __name__ == "__main__":
    demo = LinkedList()
    for v in [1, 2, 3, 4]:
        demo.append(v)
    print(demo.to_list())
    demo.reverse()
    print(demo.to_list())
