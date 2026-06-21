# Phase 2 面试算法题集

本题集借鉴 [lvy010/Algo-Atlas](https://github.com/lvy010/Algo-Atlas) 的早期学习顺序，并根据当前 Python 基础、一个月周期和面试模式识别目标进行缩减。

路线：Hash Map 基线复刷 → Two Pointers → Sliding Window。

## 筛选原则

- 优先保留能形成可复用模式的代表题。
- Phase 2 只增加 12 道新题，不追求原仓库规模。
- 现有 6 道 Hash Map 题用于复刷和模式总结，不计入 12 道新题。
- 未完成的题只存在于题集，不提前创建空白题解。

## 四周题集

| 周次 | 顺序 | 模式 | 题目 | 难度 | 状态 |
| --- | ---: | --- | --- | --- | --- |
| Week 1 | 1 | Two Pointers | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | `backlog` |
| Week 1 | 2 | Two Pointers | [202. Happy Number](https://leetcode.com/problems/happy-number/) | Easy | `backlog` |
| Week 1 | 3 | Two Pointers | [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | `backlog` |
| Week 2 | 4 | Two Pointers | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | `backlog` |
| Week 2 | 5 | Two Pointers | [15. 3Sum](https://leetcode.com/problems/3sum/) | Medium | `backlog` |
| Week 2 | 6 | Two Pointers | [18. 4Sum](https://leetcode.com/problems/4sum/) | Medium | `backlog` |
| Week 3 | 7 | Sliding Window | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | `backlog` |
| Week 3 | 8 | Sliding Window | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | `backlog` |
| Week 3 | 9 | Sliding Window | [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | `backlog` |
| Week 4 | 10 | Sliding Window | [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium | `backlog` |
| Week 4 | 11 | Sliding Window | [1658. Minimum Operations to Reduce X to Zero](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/) | Medium | `backlog` |
| Week 4 | 12 | Sliding Window | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | `backlog` |

`202. Happy Number` 既可以使用 Hash Set 检测循环，也可以使用快慢指针。本阶段将它归入 Two Pointers，用于训练 Floyd cycle detection；题解中应同时记录两种模式的联系。

## 状态

- `backlog`：尚未开始。
- `learning`：已经尝试，但不能稳定独立完成。
- `review`：已经理解，等待无提示复刷。
- `mastered`：无提示独立完成，并能解释模式、复杂度和边界条件。
