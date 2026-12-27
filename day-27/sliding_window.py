"""Day 27: sliding window.

Longest substring without repeating characters. Keep a window [left, right]
with no repeats: move right one step at a time, and when a character repeats
inside the window, jump left just past its previous occurrence. Remembering
the last index of each character makes the whole scan O(n).
"""


def longest_unique_substring(s):
    last_seen = {}
    left = 0
    best = ""
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > len(best):
            best = s[left:right + 1]
    return best


if __name__ == "__main__":
    assert longest_unique_substring("abcabcbb") == "abc"
    assert longest_unique_substring("bbbbb") == "b"
    assert longest_unique_substring("pwwkew") == "wke"
    assert longest_unique_substring("") == ""
    assert longest_unique_substring("abcdef") == "abcdef"
    assert longest_unique_substring("abba") == "ab"
    print("All tests passed.")
