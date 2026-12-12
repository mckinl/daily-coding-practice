# Day 12: anagram（字母异位词）

## 做法

- 两个字符串如果用到的字母和每个字母的次数都完全相同，就是字母异位词，比如 `listen` 和 `silent`。
- 长度不同直接返回 `False`；否则用 `collections.Counter` 分别统计两个字符串（先转小写）的字母次数，统计结果相同就是异位词。
- 时间复杂度 O(n)，只需要扫一遍每个字符串。

## 运行方法

```bash
python3 day-12/anagram.py
```

内置 `assert` 自测通过后会打印示例：

```
listen silent -> True
hello world -> False
triangle integral -> True
```
