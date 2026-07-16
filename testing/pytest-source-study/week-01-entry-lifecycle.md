# Week 1：入口与生命周期

## 核心问题

一条 `python -m pytest` 命令，如何经过参数解析、配置加载和 Session，最终得到退出码？

## 源码路线

1. `src/pytest/__main__.py`
2. `src/_pytest/config/__init__.py` 中的 `_console_main`、`main`、`Config`
3. `src/_pytest/main.py` 中的 `wrap_session`、`_main`、`Session`
4. `src/_pytest/hookspec.py` 中的启动、收集和 Session hooks

```mermaid
flowchart LR
    A["python -m pytest"] --> B["pytest.__main__"]
    B --> C["_console_main"]
    C --> D["Config / PluginManager"]
    D --> E["pytest_cmdline_main hook"]
    E --> F["wrap_session"]
    F --> G["collection"]
    G --> H["runtest loop"]
    H --> I["sessionfinish / ExitCode"]
```

## 本周动作

- [ ] 手写一次从入口到 `ExitCode` 的调用链，并给每条边标出函数调用或 hook 调用。
- [ ] 运行 `experiments/week01/test_lifecycle_probe.py`，解释为什么 setup、call、teardown 是三个 report。
- [ ] 比较 `pytest.main()` 与命令行入口的职责差异。
- [ ] 用架构量表分析“用 hook 驱动生命周期”的一个优点和一个代价。

## 完成证据

- 调用链：在本页追加本人确认后的版本。
- 运行命令和结果：记录 pytest 版本、通过数和日期。
- 仍未解决的问题：必须来自实际跟读，不能预填答案。
