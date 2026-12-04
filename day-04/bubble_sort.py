"""Day 4: bubble sort（冒泡排序）.

Repeatedly step through the list, compare adjacent items and swap them
if they are in the wrong order. After each pass the largest remaining
item has "bubbled" to the end, so the next pass can ignore it.
"""


def bubble_sort(values):
    """Return a new list with the items of `values` in ascending order."""
    items = list(values)
    n = len(items)
    for end in range(n, 0, -1):
        swapped = False
        for i in range(end - 1):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:
            break
    return items


# --- 自测 ---
assert bubble_sort([]) == []
assert bubble_sort([1]) == [1]
assert bubble_sort([3, 1, 2]) == [1, 2, 3]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert bubble_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]
assert bubble_sort([0, -1, 5, -3]) == [-3, -1, 0, 5]
assert bubble_sort(["b", "a", "c"]) == ["a", "b", "c"]


if __name__ == "__main__":
    for sample in [[5, 2, 9, 1], [3, 1, 2], [1, 2, 3]]:
        print(sample, "->", bubble_sort(sample))
