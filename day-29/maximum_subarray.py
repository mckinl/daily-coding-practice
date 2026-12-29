"""Day 29: maximum subarray sum with Kadane's algorithm."""


def maximum_subarray(nums):
    """Return the largest sum of any contiguous non-empty subarray.

    Kadane's algorithm scans once, keeping the best sum of a subarray
    ending at the current position. That running sum either extends
    the previous subarray or restarts at the current element,
    whichever is larger, so the whole scan is O(n) time and O(1)
    extra space. Raises ValueError for an empty list.
    """
    if not nums:
        raise ValueError("nums must not be empty")
    best_ending_here = nums[0]
    best_so_far = nums[0]
    for value in nums[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


if __name__ == "__main__":
    assert maximum_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert maximum_subarray([1]) == 1
    assert maximum_subarray([5, 4, -1, 7, 8]) == 23
    assert maximum_subarray([-3, -1, -2]) == -1
    assert maximum_subarray([2, -1, 2]) == 3
    try:
        maximum_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty list should raise ValueError")
    print("All tests passed.")
