# Day 13: Palindrome Check

Check whether a string is a palindrome (reads the same forwards and
backwards), ignoring case, spaces, and punctuation.

## Approach

1. Keep only alphanumeric characters and lowercase them.
2. Walk two pointers inward from both ends, comparing characters.
3. If any pair differs, it is not a palindrome; otherwise it is.

Time complexity is O(n), and the cleaned list uses O(n) extra space.

## Run

```bash
python3 day-13/palindrome.py
```

The script runs a few `assert` self-tests and prints
`All tests passed.` when they succeed.
