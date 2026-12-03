"""Day 3: Binary Search（二分查找）

在已排序的升序列表中查找目标值，返回其下标；不存在时返回 -1。
同时提供一个返回插入位置的变体（bisect 风格）。
"""


def binary_search(nums, target):
    """返回 target 在 nums 中的下标，未找到返回 -1。"""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def insertion_index(nums, target):
    """返回 target 应插入的位置，使列表保持升序（即第一个 >= target 的下标）。"""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    # binary_search 自测
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search([1, 2, 2, 2, 3], 2) in (1, 2, 3)
    assert binary_search(list(range(0, 1000, 2)), 998) == 499
    assert binary_search(list(range(0, 1000, 2)), 999) == -1

    # insertion_index 自测
    assert insertion_index([], 5) == 0
    assert insertion_index([1, 3, 5, 7], 0) == 0
    assert insertion_index([1, 3, 5, 7], 4) == 2
    assert insertion_index([1, 3, 5, 7], 5) == 2
    assert insertion_index([1, 3, 5, 7], 9) == 4

    print("All tests passed.")
