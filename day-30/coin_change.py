"""Day 30: coin change with dynamic programming."""


def coin_change(coins, amount):
    """Return the fewest coins needed to make amount, or -1 if impossible.

    dp[a] is the fewest coins for amount a. Build up from 0: for each
    amount, try every coin not larger than it and take one plus the
    best result for the remainder. Runs in O(amount * len(coins)) time
    and O(amount) space. Amount 0 needs no coins.
    """
    if amount < 0:
        raise ValueError("amount must not be negative")
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2
    assert coin_change([186, 419, 83, 408], 6249) == 20
    try:
        coin_change([1], -1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative amount should raise ValueError")
    print("All tests passed.")
