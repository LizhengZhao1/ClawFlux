# Agent Panel UI (MVP)

Agent Panel 用于验证「多 subagent 状态透明化」。

## 页面结构

- 选择 task
- subagent 列表（卡片）
- subagent 详情页

## 字段对齐

列表字段来自 `SubAgentSummaryResponse`：

- `agent_name`, `agent_role`, `status`, `current_action`
- `assigned_input`, `output_artifact_count`
- `need_user_input`, `need_approval`, `error_message`, `updated_at`

详情字段来自 `SubAgentRunResponse`。

## API 映射

- 列表：`GET /subagents?task_id={uuid}&run_id={uuid}`（MVP 只要求 task_id）
- 详情：`GET /subagents/{subagent_run_id}`

