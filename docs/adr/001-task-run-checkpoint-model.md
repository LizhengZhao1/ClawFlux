# ADR 001: Task-Run-Checkpoint Model

## Context

产品需要支持任务执行过程的可视化与回滚，必须将任务、执行与快照分离建模。

## Decision

- Task 表示用户意图与生命周期
- Run 表示一次执行实例
- Checkpoint 表示执行过程的可回滚快照
- Artifact 表示结果产物版本
- Action 表示控制操作

## Consequences

- 可基于 Task 聚合 Run 与 Artifact
- 可通过 Checkpoint 回滚执行流
- 结构化事件可以绑定 Task 与 Run
