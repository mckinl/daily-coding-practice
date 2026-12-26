"""Day 26: trie (prefix tree).

Each node holds a dict of children keyed by character and a flag marking
the end of a word. insert / search / starts_with are O(len(word)).
"""


class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self._root = _Node()

    def insert(self, word):
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        node.is_end = True

    def _walk(self, prefix):
        node = self._root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "banana", "band"]:
        trie.insert(word)
    assert trie.search("apple") and trie.search("app")
    assert not trie.search("appl") and not trie.search("ban")
    assert trie.starts_with("ap") and trie.starts_with("ban")
    assert not trie.starts_with("cat")
    assert trie.search("") is False
    print("All tests passed.")
