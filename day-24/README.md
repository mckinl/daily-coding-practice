# Day 24: LRU cache

A least-recently-used (LRU) cache with O(1) `get`/`put`, built on
`collections.OrderedDict`.

## Approach

- Every `get`/`put` moves the key to the most-recent end of the
  `OrderedDict` with `move_to_end`.
- When a `put` makes the cache exceed its capacity, the entry at the
  front (least recently used) is evicted with `popitem(last=False)`.
- Updating an existing key also refreshes its recency.

## Run

```bash
python3 day-24/lru_cache.py
```
