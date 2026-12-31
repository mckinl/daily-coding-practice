# Day 31: edit distance

Levenshtein distance between two strings: the fewest insertions,
deletions, or substitutions that turn one into the other. The DP keeps
only two rows — `prev[j]` is the distance for the part of the first
string seen so far against `b[:j]` — and each new character takes the
cheapest of delete, insert, and substitute-or-match. That is
O(len(a) * len(b)) time and O(len(b)) space.

Run it with:

```bash
python3 day-31/edit_distance.py
```
