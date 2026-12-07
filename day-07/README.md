# Day 7: recursive Fibonacci（递归斐波那契）

## 做法

- 斐波那契数列从 0、1 开始，之后每一项是前两项之和：`F(n) = F(n-1) + F(n-2)`。
- 直接递归会反复算同一个值，所以用 `functools.lru_cache` 做记忆化，算过的值直接取缓存。
- 负数输入抛 `ValueError`；`fib_sequence` 返回前 n 项组成的列表。

## 运行方法

```bash
python3 day-07/fibonacci.py
```

内置 `assert` 自测通过后会打印：

```
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```
