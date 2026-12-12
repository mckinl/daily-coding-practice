"""Day 12: anagram（字母异位词）.

Two strings are anagrams if they use exactly the same letters the
same number of times. Count the letters of the first string, then
subtract the letters of the second; if every count ends at zero,
they are anagrams.
"""

from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if `a` and `b` are anagrams of each other."""
    if len(a) != len(b):
        return False
    return Counter(a.lower()) == Counter(b.lower())


# --- 自测 ---
assert is_anagram("listen", "silent") is True
assert is_anagram("triangle", "integral") is True
assert is_anagram("Dormitory", "dirtyroom") is True
assert is_anagram("hello", "world") is False
assert is_anagram("abc", "ab") is False
assert is_anagram("", "") is True
assert is_anagram("aab", "abb") is False


if __name__ == "__main__":
    for a, b in [("listen", "silent"), ("hello", "world"), ("triangle", "integral")]:
        print(a, b, "->", is_anagram(a, b))
