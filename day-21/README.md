# Day 21: Union-Find

A disjoint set union (union-find) over elements `0..n-1`:

- `find(x)` returns the representative of `x`'s group, compressing the
  path so later lookups are faster.
- `union(a, b)` merges two groups using union by rank, returning
  `False` if they were already in the same group.
- `connected(a, b)` checks whether two elements share a group, and
  `groups` tracks how many separate groups remain.

## Run

```bash
python3 day-21/union_find.py
```

The script runs a few `assert` self-tests and prints
`All union-find tests passed.` when they succeed.
