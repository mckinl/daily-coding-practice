"""Day 21: Union-Find (disjoint set union).

Tracks which elements belong to the same group. Path compression in
find() and union by rank keep operations almost constant time.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.groups = n

    def find(self, x):
        # Walk to the root, then point every node on the path at it.
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # Attach the shorter tree under the taller one.
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def main():
    uf = UnionFind(6)
    assert uf.groups == 6
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert not uf.union(0, 2)  # already in the same group
    assert uf.union(3, 4)
    assert uf.groups == 3  # {0,1,2}, {3,4}, {5}
    assert uf.union(2, 4)
    assert uf.connected(0, 4)
    assert uf.groups == 2
    print("All union-find tests passed.")


if __name__ == "__main__":
    main()
