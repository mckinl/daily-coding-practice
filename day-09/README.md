# Day 9: linked list（链表）

## 做法

- 实现一个最简单的单向链表：`Node` 存值和下一个节点的指针，`LinkedList` 管头节点。
- `append`：沿着 `next` 走到尾部再挂上新节点；空链表直接把新节点当头。
- `find`：从头逐个比较，找到了返回该节点，找不到返回 `None`。
- `reverse`：原地反转，逐个把 `next` 指针指回前一个节点，最后头节点换成原来的尾节点。

## 运行方法

```bash
python3 day-09/linked_list.py
```

内置 `assert` 自测通过后会打印示例：

```
[1, 2, 3, 4]
[4, 3, 2, 1]
```
