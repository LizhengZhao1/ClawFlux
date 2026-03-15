# Subagents

## 目标

为 Agent Panel 提供结构化 subagent 运行信息。

## 模型

SubAgentRun 字段：

- subagent_run_id
- parent_task_id
- parent_run_id
- agent_name
- agent_role
- status
- current_step
- current_action
- assigned_input
- output_artifact_ids
- need_user_input
- need_approval
- error_message
- started_at
- updated_at

## 查询接口

- GET /subagents?task_id={uuid}&run_id={uuid}
- GET /subagents/{subagent_run_id}
