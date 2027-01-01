"""Day 32: longest increasing subsequence (patience sorting)."""

from bisect import bisect_left


def lis_length(nums):
    """Return the length of the longest strictly increasing subsequence.

    Keep tails[k] = the smallest possible last value of an increasing
    subsequence of length k + 1 seen so far. Each new number either
    extends the longest subsequence or replaces the first tail that is
    >= it, keeping future extensions as easy as possible. Runs in
    O(n log n) time and O(n) space.
    """
    tails = []
    for num in nums:
        index = bisect_left(tails, num)
        if index == len(tails):
            tails.append(num)
        else:
            tails[index] = num
    return len(tails)


if __name__ == "__main__":
    assert lis_length([]) == 0
    assert lis_length([7]) == 1
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([0, 1, 0, 3, 2, 3]) == 4
    assert lis_length([7, 7, 7, 7]) == 1
    assert lis_length([5, 4, 3, 2, 1]) == 1
    assert lis_length([1, 2, 3, 4, 5]) == 5
    print("All tests passed.")
