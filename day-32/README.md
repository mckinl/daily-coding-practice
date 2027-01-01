# Day 32: longest increasing subsequence

Length of the longest strictly increasing subsequence, found with the
patience-sorting method in O(n log n) time.

## Approach

- Keep `tails[k]` = the smallest possible last value of an increasing
  subsequence of length `k + 1` seen so far; `tails` stays sorted.
- For each number, binary-search (`bisect_left`) for the first tail
  that is `>=` it and replace that tail — a smaller ending can only
  help future extensions. If no such tail exists, the number extends
  the longest subsequence by one.
- The answer is `len(tails)`. Note `tails` itself is not necessarily
  a subsequence of the input; only its length is meaningful.

Run it with:

```bash
python3 day-32/longest_increasing_subsequence.py
```
