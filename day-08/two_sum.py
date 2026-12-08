"""Day 8: two sum（两数之和）.

Given a list of numbers and a target, find two numbers that add up
to the target and return their indices. A hash table keeps each number
seen so far, so the complement can be found in one pass.
"""


def two_sum(nums, target):
    """Return (i, j) such that nums[i] + nums[j] == target, or None."""
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return (seen[need], i)
        seen[num] = i
    return None


# --- 自测 ---
assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([3, 3], 6) == (0, 1)
assert two_sum([1, 2, 3], 7) is None
assert two_sum([], 0) is None
assert two_sum([-1, -2, -3, -4], -6) == (1, 3)


if __name__ == "__main__":
    for nums, target in [([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([1, 2, 3], 7)]:
        print(nums, target, "->", two_sum(nums, target))
