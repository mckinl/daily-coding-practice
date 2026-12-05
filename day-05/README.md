# Day 5: word frequency（词频统计）

## 做法

- 把文本按空白切成单词，统一转小写，并去掉单词两端的标点符号（如逗号、句号）。
- 用一个字典做计数：`counts[word] = counts.get(word, 0) + 1`，第一次出现记 1，之后每次 +1。
- `top_words` 把字典按出现次数从高到低排序，次数相同时按字母顺序排，取前 N 个。

## 运行方法

```bash
python3 day-05/word_frequency.py
```

内置 `assert` 自测通过后会打印示例：

```
{'the': 4, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 1, 'was': 2, 'happy': 2, 'and': 1, 'dog': 1, 'too': 1}
[('the', 4), ('cat', 2), ('happy', 2)]
```
