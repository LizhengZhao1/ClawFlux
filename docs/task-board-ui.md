# Task Board UI (MVP)

Task Board 是主界面之一，用于快速感知任务总览与阻塞点。

## 页面结构

- 状态筛选（All / Running / WaitingForInput / WaitingForApproval / Paused / Failed / Completed / Accepted）
- 任务分组列表（按 status 分组）
- 每个任务卡片的最小字段与控制入口

## 字段对齐

任务卡片字段来自 `TaskSummaryResponse`：

- `title`, `type`, `status`, `current_stage`, `current_node`
- `progress`, `risk_level`, `updated_at`
- `needs_user_input`, `needs_approval`, `has_rollback_points`, `active_subagent_count`

## API 映射

- 列表：`GET /tasks`，可选 `status=TaskStatus`
- 控制动作：`POST /tasks/{task_id}/actions`（pause/resume/retry/stop 等）
- 详情跳转：前端路由 `/tasks/{task_id}`，后端数据来自 `GET /tasks/{task_id}/detail`

