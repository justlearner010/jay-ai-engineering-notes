# 1. Two Sum

- [返回算法模式库](../../README.md)
- [查看 Hash Map 模式](../../patterns/hash-map.md)

## 题目信息

- 链接：https://leetcode.com/problems/two-sum/
- 难度：Easy
- 模式：Hash Map
- 状态：`review`
- 首次通过：2026-06-07
- 下次复刷：需要重新安排
- 面试验收：能解释为什么一遍哈希是 O(n)

## 题意复述

给定一个数组和 `target`，返回两个和为 `target` 的元素下标。例如 `[2, 7, 11, 12, 3]` 和 `target = 9` 返回 `[0, 1]`。

## 模式识别信号

需要在遍历时查询“另一个数是否已经出现”。Hash Map 用空间换时间，可以避免二重循环。

## 第一次思路与卡点

- 第一反应：二重循环暴力解。
- 问题：时间复杂度太高。
- 卡点：对 Python 遍历语法不熟悉。

## 最终解法

1. 建立字典记录已经见过的数字及其下标。
2. 遍历数组，计算 `need = target - num`。
3. 如果 `need` 已存在，返回两个下标；否则记录当前数字。

## Python 实现

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, number in enumerate(nums):
            needed = target - number
            if needed in seen:
                return [seen[needed], index]
            seen[number] = index
        return []
```

## 复杂度

- 时间复杂度：O(n)，数组只遍历一次。
- 空间复杂度：O(n)，最坏情况下字典保存所有元素。

## 错误记录

- 曾遗漏边界条件。
- 曾写错循环条件。
- 需要复刷确认：空数组、没有答案和重复数字输入下的行为。

## 补充知识点

`enumerate(nums)` 会同时提供下标和值，比通过 `range(len(nums))` 再索引数组更直接。例如遍历 `[2, 7, 11, 15]` 时依次得到 `(0, 2)`、`(1, 7)`、`(2, 11)`、`(3, 15)`。

## 面试表达

需要复刷后补充一段无提示口头表达。
