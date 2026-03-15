# ADR 003: Realtime Event Design

## Context

任务执行过程需要实时反馈给 Task Dashboard，事件模型必须结构化。

## Decision

- 事件类型包括 task_created、run_created、stage_changed、node_started、node_completed、artifact_generated、waiting_for_input、waiting_for_approval、rollback_requested、rollback_completed、task_completed、task_failed、subagent_assigned、subagent_started、subagent_progress_updated、subagent_waiting_input、subagent_waiting_approval、subagent_completed、subagent_failed、tool_call_started、tool_call_completed、tool_call_failed、file_plan_generated、command_requested、command_completed、local_summary_generated
- 事件与 Task、Run 关联
- Event Bus 抽象可替换为 WebSocket/SSE

## Consequences

- 前端可按事件类型渲染 timeline 与状态条
- 服务端可通过事件实现可观察执行
