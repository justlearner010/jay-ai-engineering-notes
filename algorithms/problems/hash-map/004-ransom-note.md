# 383. Ransom Note

- [返回算法模式库](../../README.md)
- [查看 Hash Map 模式](../../patterns/hash-map.md)

## 题目信息

- 链接：https://leetcode.com/problems/ransom-note/
- 难度：Easy
- 模式：Counter / Hash Map
- 状态：`learning`
- 面试验收：能比较需求频率和可用频率

## 当前理解

这道题需要判断 `magazine` 中的字符数量是否足够构成 `ransomNote`，核心不是字符是否存在，而是每个字符的可用次数是否足够。现有笔记尚未形成独立实现和复杂度分析证据。

## 下次练习重点

- 分别建立需求频率和可用频率。
- 说明为什么只使用 Set 不足以解决重复字符问题。
- 验证空目标字符串、字符不足和重复字符三类输入。
