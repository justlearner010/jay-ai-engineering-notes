# Week 2：收集系统

## 核心问题

目录、Python 文件、类和函数如何被收集成节点树，`-k`、node id 和参数化又在哪个阶段生效？

## 源码路线

- `src/_pytest/nodes.py`：`Node`、`Collector`、`Item`。
- `src/_pytest/main.py`：`Session` 与目录收集。
- `src/_pytest/python.py`：Module、Class、Function 及参数化收集。
- `src/_pytest/hookspec.py`：collection hooks。

## 本周实验契约

在本目录新增一个最小测试树，至少包含普通函数、测试类和参数化函数。分别运行 `--collect-only -q`、精确 node id 和 `-k`，保存输出并画出节点树。

## 完成证据

- [ ] 一张 Collector/Item 树及每个 node id 的来源。
- [ ] 一组可重复执行的 collection 命令。
- [ ] 对“节点对象模型”的优点与代价分析。
- [ ] 一个实际跟读后仍未解决的问题。
