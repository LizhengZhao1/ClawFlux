# ADR 008: SubAgentRun Model

## Context

多 subagent 并行执行需要独立的执行状态模型。

## Decision

- 新增 SubAgentRun 作为 Task/Run 的子执行模型
- 与 Task/Run 独立生命周期与状态枚举
- Agent Panel 以 SubAgentRun 作为唯一数据来源

## Consequences

- Repository、Service 与 API 需新增 SubAgentRun 支持
