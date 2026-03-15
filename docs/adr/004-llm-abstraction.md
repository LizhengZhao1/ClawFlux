# ADR 004: LLM Abstraction

## Context

业务代码需要统一的 LLM 调用入口，避免厂商 SDK 分散。

## Decision

- 定义 LLMClient 抽象接口
- 通过 factory 根据配置选择 provider
- 提供 fake 与 openai_stub 实现
- 支持角色模型配置入口

## Consequences

- Workflow 与 Service 只依赖抽象层
- 测试可使用 fake provider
