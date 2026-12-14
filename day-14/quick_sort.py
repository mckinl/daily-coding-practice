"""Day 14: quick sort（快速排序）.

Pick a pivot, split the rest into smaller and larger values, then
sort each side recursively and join them around the pivot.
"""


def quick_sort(nums):
    """Return a new list with `nums` sorted ascending."""
    if len(nums) <= 1:
        return list(nums)
    pivot = nums[len(nums) // 2]
    smaller = [n for n in nums if n < pivot]
    equal = [n for n in nums if n == pivot]
    larger = [n for n in nums if n > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


# --- 自测 ---
assert quick_sort([]) == []
assert quick_sort([1]) == [1]
assert quick_sort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert quick_sort([7, 7, 7]) == [7, 7, 7]
assert quick_sort([-2, 3, -5, 0]) == [-5, -2, 0, 3]


if __name__ == "__main__":
    print(quick_sort([3, 6, 8, 10, 1, 2, 1]))
