# Day 16: Hash Table

A small hash table built from scratch using separate chaining: each bucket
holds a list of `(key, value)` pairs, so keys that hash to the same bucket
simply share that list.

Supported operations: `put` (insert or update), `get` (with a default),
`delete`, `in` membership test, and `len`.

## Run

```bash
python3 day-16/hash_table.py
```

The script runs a few `assert` self-tests, including updating an existing
key, deleting keys, and inserting 50 keys to exercise collisions.
