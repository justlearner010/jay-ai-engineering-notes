# Week 4：执行、报告与贡献演练

## 核心问题

setup/call/teardown 如何产生 `TestReport`，终端插件如何汇总结果，一个真实 bug 又如何跨越这些边界？

## 源码路线

- `src/_pytest/runner.py`：runtest protocol 与三个阶段。
- `src/_pytest/reports.py`：`TestReport`。
- `src/_pytest/terminal.py`：终端汇总和 Session duration。
- `src/_pytest/pytester.py`：pytest 自己如何做黑盒测试。

## 历史 issue 演练

- Issue：[pytest can report negative duration due to time.time() #13384](https://github.com/pytest-dev/pytest/issues/13384)
- 修复：[Replace time.time() with perf_counter() #13394](https://github.com/pytest-dev/pytest/pull/13394)
- 修复合并提交：`8173aa812253aa263b43cd52c80d605470d0c13f`

先阅读 issue，不看 PR diff，自己回答：哪些时长必须使用单调时钟，哪些时间戳仍需要墙上时钟？在本地 `study/issue-13384-repro` 分支尝试写出失败测试和最小修复；完成后再与 PR 对照。不要发布 PR。

## 完成证据

- [ ] setup/call/teardown → TestReport → terminal summary 调用链。
- [ ] 能失败的历史回归测试及失败原因。
- [ ] 自己的最小修复、针对性通过结果和与上游修复的差异。
- [ ] 对“墙上时钟/单调时钟边界”的优点与代价分析。
- [ ] 一个仍未解决的问题，以及是否进入真实贡献的决定。
