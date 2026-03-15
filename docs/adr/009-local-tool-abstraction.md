# ADR 009: Local Tool Abstraction

## Context

本地文件与命令能力需要统一抽象与审批语义。

## Decision

- 新增 app/tools 抽象层
- ToolRequest/ToolResult 统一结构化输出
- 高风险工具返回 requires_approval

## Consequences

- 业务层不得直接调用本地文件/命令 API
- HITL 需要处理审批流
