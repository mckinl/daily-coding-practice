# Day 10: file handling（文件处理）

## 做法

- 打开一个文本文件，统计行数、单词数、字符数和最长行的长度。
- `file_stats` 用 `open(..., encoding="utf-8")` 读入全文，`splitlines()` 计行，`split()` 计词，`len()` 计字符。
- 脚本自带一个示例文件 `sample.txt`，直接运行就能看到结果，不需要另外准备输入。

## 运行方法

```bash
python3 day-10/file_stats.py
```

内置 `assert` 自测通过后会打印示例：

```
sample.txt: {'lines': 3, 'words': 8, 'chars': 40, 'longest_line': 13}
```
