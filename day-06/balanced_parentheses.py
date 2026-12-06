"""Day 6: balanced parentheses（括号匹配）.

Use a stack to check whether every opening bracket in a string is
closed by the matching kind, in the right order.
"""

PAIRS = {"(": ")", "[": "]", "{": "}"}


def is_balanced(text: str) -> bool:
    """Return True if all brackets in `text` are correctly matched."""
    stack = []
    for ch in text:
        if ch in PAIRS:
            stack.append(ch)
        elif ch in PAIRS.values():
            if not stack or PAIRS[stack.pop()] != ch:
                return False
    return not stack


# --- 自测 ---
assert is_balanced("") is True
assert is_balanced("()") is True
assert is_balanced("([])") is True
assert is_balanced("{[()]}") is True
assert is_balanced("a + (b * [c - {d}])") is True
assert is_balanced("(") is False
assert is_balanced(")") is False
assert is_balanced("([)]") is False
assert is_balanced("{[}") is False
assert is_balanced("((())") is False
assert is_balanced("no brackets here") is True


if __name__ == "__main__":
    for sample in ["([])", "([)]", "{[()]}", "a + (b * [c])"]:
        print(f"{sample!r:20} -> {is_balanced(sample)}")
