# Day 1: prime check

## 做法

- 小于 2 的整数不是素数；2 是唯一的偶素数。
- 大于 2 的偶数直接排除；再用 3、5、7……等奇数试除到 `sqrt(n)`，能整除就不是素数。
- `prime_check.py` 里有少量 `assert` 自测，覆盖素数、合数、0、1 和负数。

## 运行方法

```bash
python3 day-01/prime_check.py
```

预期输出：

```
2 True
3 True
4 False
17 True
97 True
100 False
```
