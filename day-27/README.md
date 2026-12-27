# Day 27: sliding window

Longest substring without repeating characters. A window `[left, right]`
slides over the string: `right` advances one character at a time, and when
that character already occurs inside the window, `left` jumps just past its
previous occurrence (tracked in a last-seen dict). Each character enters and
leaves the window at most once, so the scan is O(n).

Run it:

```bash
python3 day-27/sliding_window.py
```
