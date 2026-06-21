# 347. Top K Frequent Elements

- [返回算法模式库](../../README.md)
- [查看 Hash Map 模式](../../patterns/hash-map.md)

## 题目信息

- 链接：https://leetcode.com/problems/top-k-frequent-elements/
- 难度：Medium
- 模式：Counter / Heap
- 状态：`learning`
- 面试验收：能讲清 Top K 的堆解法

## 题意复述

给定整数数组和 `k`，返回出现频率最高的 `k` 个元素。例如 `nums = [1, 1, 1, 2, 2, 3]`、`k = 2` 返回 `[1, 2]`。

## 模式识别信号

题目同时出现“频率统计”和“前 K 个”。Counter 负责统计，Top K 还需要理解堆、桶排序或库函数内部行为。

## 第一次思路与卡点

第一反应是用 `Counter.most_common(k)`。卡点是返回结果同时包含 Key 和 Value，不知道如何只保留元素。

## 当前实现

```python
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        return [number for number, _ in counts.most_common(k)]
```

下划线用于表示当前不关心的频率值。

## 尚未完成的验收

- 解释 `most_common(k)` 的复杂度。
- 独立实现大小为 `k` 的最小堆解法。
- 比较堆解法与桶排序解法。
- 验证 `k = 1`、所有频率相同和负数输入。
