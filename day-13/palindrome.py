"""Day 13: Palindrome check.

A palindrome reads the same forwards and backwards. This version
ignores case, spaces, and punctuation, so "A man, a plan, a canal:
Panama" counts as a palindrome.
"""


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome, ignoring non-alphanumerics."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("racecars")
    print("All tests passed.")
