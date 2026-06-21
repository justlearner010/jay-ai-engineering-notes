# 217. Contains Duplicate

- [返回算法模式库](../../README.md)
- [查看 Hash Map 模式](../../patterns/hash-map.md)

## 题目信息

- 链接：https://leetcode.com/problems/contains-duplicate/
- 难度：Easy
- 模式：Set
- 状态：`review`
- 首次通过：2026-06-07
- 下次复刷：需要重新安排
- 面试验收：能解释 Set 去重和查询复杂度

## 题意复述

给定一个数组，只要有一个数字出现至少两次就返回 `True`，否则返回 `False`。

## 模式识别信号

题目只关心元素是否重复，不需要保存下标或计数，因此使用 Set 保存已经出现的值。

## 第一次思路与卡点

最初想到 `list(dict.fromkeys(...))` 去重，后来改为在遍历中使用 Set，能够在发现第一个重复值时提前返回。

## 最终解法

1. 创建空 Set。
2. 遍历数组；如果数字已经在 Set 中，立即返回 `True`。
3. 否则加入 Set；遍历结束后返回 `False`。

## Python 实现

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for number in nums:
            if number in seen:
                return True
            seen.add(number)
        return False
```

## 复杂度

- 时间复杂度：平均 O(n)。
- 空间复杂度：O(n)。

## 边界条件

- 空数组和单元素数组应返回 `False`。
- 第一个重复值可能出现在数组末尾。

## 面试表达

需要复刷后补充一段无提示口头表达。
