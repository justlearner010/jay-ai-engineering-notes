# Hash Map / Set 面试模式

- [返回算法模式库](../README.md)
- [查看本模式题目](../problems/hash-map/)

## 识别信号

看到以下需求时，应优先考虑 Hash Map 或 Set：

- 判断一个值是否已经出现。
- 在遍历过程中快速查找配对值。
- 统计元素出现次数。
- 按某个稳定特征分组。
- 根据频率继续处理 Top K 等问题。

## Set 还是字典

- 只关心“是否出现”：使用 Set。
- 需要保存下标、次数或分组：使用字典。
- 需要频率统计：可以使用字典，也可以使用 `collections.Counter`。

## 模板一：重复检测

```python
seen = set()
for item in items:
    if item in seen:
        return True
    seen.add(item)
```

平均时间复杂度为 O(n)，空间复杂度为 O(n)。

## 模板二：补数查询

```python
seen = {}
for index, value in enumerate(values):
    needed = target - value
    if needed in seen:
        return [seen[needed], index]
    seen[value] = index
```

关键是不先写入当前元素，避免同一个位置被使用两次。

## 模板三：频率统计

```python
from collections import Counter

counts = Counter(items)
```

如果面试官要求说明底层过程，应能使用普通字典手写计数，而不是只会调用 Counter。

## 模板四：稳定分组 Key

```python
from collections import defaultdict

groups = defaultdict(list)
for item in items:
    key = build_stable_key(item)
    groups[key].append(item)
```

核心问题不是字典语法，而是不同输入在“属于同组”时必须产生完全相同的 Key。

## Top K 延伸

Hash Map 或 Counter 只负责得到频率。选择频率最高的 K 个元素还可能使用：

- `Counter.most_common(k)`：适合快速实现，但需要了解复杂度。
- 大小为 K 的最小堆：适合流式保留当前 Top K。
- 桶排序：频率上界明确时可以达到线性级别。

## 常见错误

- 只使用 Set，却忽略题目需要次数或下标。
- 先写入当前元素，再查询补数，导致重复使用同一位置。
- 分组 Key 不稳定，等价输入得到不同 Key。
- 只会调用 Counter，无法解释普通字典计数。
- 把哈希查询平均 O(1) 错写成整个算法 O(1)。

## 代表题

1. [1. Two Sum](../problems/hash-map/001-two-sum.md)：补数查询。
2. [217. Contains Duplicate](../problems/hash-map/002-contains-duplicate.md)：Set 重复检测。
3. [242. Valid Anagram](../problems/hash-map/003-valid-anagram.md)：字符频率比较。
4. [383. Ransom Note](../problems/hash-map/004-ransom-note.md)：需求频率与可用频率。
5. [49. Group Anagrams](../problems/hash-map/005-group-anagrams.md)：稳定分组 Key。
6. [347. Top K Frequent Elements](../problems/hash-map/006-top-k-frequent-elements.md)：频率统计与 Top K。

## 当前薄弱点

- Valid Anagram 与 Ransom Note 尚缺独立实现证据。
- Top K 尚未完成堆解法验收。
- 已有正确实现的题仍需无提示复刷，才能进入 `mastered`。
