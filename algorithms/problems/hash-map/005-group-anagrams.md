# 49. Group Anagrams

- [返回算法模式库](../../README.md)
- [查看 Hash Map 模式](../../patterns/hash-map.md)

## 题目信息

- 链接：https://leetcode.com/problems/group-anagrams/
- 难度：Medium
- 模式：Hash Key
- 状态：`review`
- 下次复刷：需要重新安排
- 面试验收：能设计稳定的分组 Key

## 题意复述

输入字符串列表，把互为字母异位词的字符串分到同一组。例如 `['eat', 'tea', 'tan', 'ate', 'nat', 'bat']`。

## 模式识别信号

题目要求“按共同特征分组”。需要构造一个稳定 Key，让属于同组的字符串映射到相同 Key。

## 第一次思路与卡点

最开始没有形成解法。需要区分“容器去重”和“为每个分组设计 Key”：Set 不能直接保存分组关系。

## 最终解法

1. 使用 `defaultdict(list)` 保存分组。
2. 对每个字符串排序，将排序结果作为 Key。
3. 把原始字符串加入对应列表，最后返回所有分组。

## Python 实现

```python
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for text in strs:
            key = "".join(sorted(text))
            groups[key].append(text)
        return list(groups.values())
```

## 复杂度

- 时间复杂度：O(n × m log m)，其中 `n` 是字符串数量，`m` 是字符串平均长度。
- 空间复杂度：O(n × m)，用于保存分组结果和排序 Key。

## 下次练习重点

- 验证空字符串、单字符和重复字符串。
- 比较“排序 Key”和“26 个字符频率元组 Key”。
- 补充无提示面试表达。
