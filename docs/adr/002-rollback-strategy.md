# ADR 002: Rollback Strategy

## Context

回滚能力是 Local AI Personal Assistant 的核心，必须支持执行回滚与产物回滚。

## Decision

- Execution Rollback 以 Checkpoint 为单位
- Artifact Rollback 以 Artifact 版本为单位
- Decision Rollback 以 Action 记录为依据
- 本地文件操作只支持计划级 rollback，真实文件撤销后续补齐

## Consequences

- API 需要提供回滚入口与状态展示
- Workflow 必须支持从 Checkpoint 恢复
- Result Center 需要展示版本历史
