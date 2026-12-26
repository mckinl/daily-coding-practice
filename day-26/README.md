# Day 26: trie

A prefix tree: each node maps characters to child nodes and flags whether
a word ends there. `insert`, `search`, and `starts_with` each walk one node
per character, so they run in O(len(word)).

Run it:

```bash
python3 day-26/trie.py
```
