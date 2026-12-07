"""Day 7: recursive Fibonacci（递归斐波那契）.

The Fibonacci sequence starts 0, 1, and each later term is the sum of
the two before it: F(n) = F(n-1) + F(n-2). A plain recursive version
recomputes the same values many times, so this one memoizes results.
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_sequence(count: int):
    """Return the first `count` Fibonacci numbers as a list."""
    return [fib(i) for i in range(count)]


# --- 自测 ---
assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(10) == 55
assert fib(20) == 6765
assert fib_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
try:
    fib(-1)
except ValueError:
    pass
else:
    raise AssertionError("fib(-1) should raise ValueError")


if __name__ == "__main__":
    print(fib_sequence(10))
