# Pytest 源码学习与开源协作训练

## 学习目标

这不是 pytest API 教程，而是一轮 4 周的源码阅读训练。目标是能够从命令入口追踪一次测试会话，解释核心模块的职责边界，并完成一次不发布的历史 issue 复现。

- 时间：每周 5–7 小时，共 4 周。
- 上游基线：`pytest-dev/pytest` 的 `main`，启动提交 `67a174fce`。
- 本地仓库：`/Users/jay/Documents/pytest 2`。
- 学习分支：只使用本地短期 `study/<topic>`，不在 fork 的 `main` 写笔记。

## 运行基线

```bash
cd "/Users/jay/Documents/pytest 2"
source .venv/bin/activate
python -m pytest testing/test_config.py -q
tox -e py314 -- testing/test_config.py -q
```

第一周的独立黑盒实验从笔记仓库运行：

```bash
cd "/Users/jay/Documents/cs-ai-learning/notes/library"
"/Users/jay/Documents/pytest 2/.venv/bin/python" -m pytest \
  testing/pytest-source-study/experiments/week01 -q
```

## 四周路线

| 周次 | 核心问题 | 学习页 | 完成状态 |
| --- | --- | --- | --- |
| Week 1 | 一条 pytest 命令如何变成一次完整 Session？ | [入口与生命周期](week-01-entry-lifecycle.md) | [ ] |
| Week 2 | 文件和函数如何变成 Collector、Item 与 node id？ | [收集系统](week-02-collection.md) | [ ] |
| Week 3 | fixture、conftest、hooks 和 pluggy 如何协作？ | [Fixture 与插件](week-03-fixtures-plugins.md) | [ ] |
| Week 4 | 执行结果如何变成 report，并如何复现真实 issue？ | [执行、报告与贡献演练](week-04-reporting-contribution.md) | [ ] |

每周只有在以下四项都有真实证据后才能勾选：调用链、可运行实验、设计优点与代价、一个仍未解决的问题。分析时统一使用[架构边界量表](architecture-review-rubric.md)。

## Git 边界

- `origin/main` 只保存上游镜像，不放个人分析。
- 同步顺序：`git fetch upstream --tags`，然后在 `main` 执行 `git merge --ff-only upstream/main`，最后普通推送到 `origin`。
- 学习实验默认只留在本地 `study/*` 分支；结论进入本笔记仓库后删除分支。
- 将来真实贡献使用 `contrib/<issue>-<description>`，从最新 `upstream/main` 创建。
- 不 force push，不直接向上游 `main` 推送，不提交纯代理生成且本人无法解释的改动。

## 第一阶段验收

- [ ] 不看笔记，口述 config → collection → runtest → report 的主生命周期。
- [ ] 用具体源码位置解释至少四类边界。
- [ ] 四周实验都能独立运行并有输出记录。
- [ ] 完成 issue #13384 的历史复现与修复对照，但不发布 PR。
- [ ] 写一页阶段复盘，决定是否开始真实 `good first issue`。
