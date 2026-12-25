# Day 25: min-heap

A binary min-heap implemented by hand on a Python list (no `heapq`).

## Approach

- The smallest element always sits at index 0; every parent is `<=` its
  children (children of `i` are `2*i + 1` and `2*i + 2`).
- `push` appends at the end, then sifts the new value up until the heap
  property holds again.
- `pop` returns the root, moves the last element to the root, then sifts
  it down, always swapping with the smaller child.
- Both operations are O(log n); `peek` is O(1).

## Run

```bash
python3 day-25/min_heap.py
```
