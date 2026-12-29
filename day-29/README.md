# Day 29: maximum subarray

Kadane's algorithm for the largest sum of any contiguous non-empty
subarray. One scan keeps the best sum of a subarray ending at the
current position: it either extends the previous subarray or restarts
at the current element, whichever is larger. That gives O(n) time
and O(1) extra space, and all-negative input correctly returns the
least negative element.

Run it with:

```bash
python3 day-29/maximum_subarray.py
```
