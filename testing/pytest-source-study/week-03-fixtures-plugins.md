# Week 3：Fixture 与插件边界

## 核心问题

fixture 的查找、依赖、缓存和 teardown 如何工作，conftest 与第三方插件又如何通过 pluggy 进入同一生命周期？

## 源码路线

- `src/_pytest/fixtures.py`：fixture 定义、查找、依赖和作用域。
- `src/_pytest/config/__init__.py`：PluginManager 与 conftest 加载。
- `src/_pytest/hookspec.py`：hook 规范。
- pluggy 的 HookCaller/HookImpl 概念，只跟到能够解释 pytest 调用为止。

## 本周实验契约

写一个局部插件，记录两个 fixture 的 setup/teardown 和至少一个 runtest hook。实验必须证明依赖顺序及 `yield` 后清理顺序，不调用真实网络、数据库或外部服务。

## 完成证据

- [ ] 一张 fixture 依赖与 teardown 逆序图。
- [ ] 一个可运行的 conftest/plugin 实验。
- [ ] 对“hook 规范与实现分离”的优点与代价分析。
- [ ] 一个实际跟读后仍未解决的问题。
