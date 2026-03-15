# ADR 007: Local Assistant Direction Shift

## Context

产品从 Mobile Agent OS 重定向为 Local AI Personal Assistant，强调本地执行与多 subagent。

## Decision

- 保留 Task/Run/Checkpoint/Artifact/Action 基础能力
- 新增 SubAgentRun 与本地工具抽象
- 以 Task Board + Agent Panel + Result Center 为主交互

## Consequences

- 文档与 API 需要同步重构
- 运行时与工具抽象成为核心模块
