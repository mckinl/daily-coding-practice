"""Day 1: prime check.

Check whether an integer is a prime number.
"""


def is_prime(n: int) -> bool:
    """Return True if n is prime, otherwise False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(17) is True
assert is_prime(97) is True
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(4) is False
assert is_prime(100) is False
assert is_prime(-5) is False


if __name__ == "__main__":
    for n in [2, 3, 4, 17, 97, 100]:
        print(n, is_prime(n))
