# Day 3: Binary Search（二分查找）

在已排序的升序列表中查找目标值。

## 做法

- `binary_search(nums, target)`：经典二分查找，返回目标值的下标，未找到返回 -1。每次取中间元素比较，把搜索区间缩小一半，时间复杂度 O(log n)。
- `insertion_index(nums, target)`：返回目标值应插入的位置（第一个 `>= target` 的下标），使列表保持升序。

## 运行

```bash
python3 day-03/binary_search.py
```

内置 `assert` 自测通过后会打印 `All tests passed.`。
