## 1. Product Overview
面向「Local AI Personal Assistant」Phase 2 的轻量 Web 控制台，用于可视化管理任务执行、查看多 subagent 状态与验收产物。
本轮范围以现有后端 API 契约（docs/api-contracts.md）为唯一对接依据，前端功能不得超出契约能力。

## 2. Core Features

### 2.1 Feature Module
本轮 Web 控制台需求由以下核心页面构成：
1. **任务控制台（任务列表）**：任务列表分组/筛选、创建任务入口、快速跳转任务详情。
2. **任务详情**：任务执行概览、时间线/事件、subagent 执行面板、HITL 输入与审批、回滚点与控制动作、产物预览入口。
3. **Agents 面板**：按任务/运行查看 subagent 列表与状态、查看单个 subagent 详情。
4. **结果中心**：按任务查看产物列表、查看产物详情与版本、产物回滚。

### 2.3 Page Details
| Page Name | Module Name | Feature description |
|---|---|---|
| 任务控制台（任务列表） | 系统状态 | 显示后端健康状态；API: `GET /health` |
| 任务控制台（任务列表） | 任务列表与筛选 | 拉取任务摘要列表并按状态筛选/分组展示；API: `GET /tasks?status=TaskStatus` |
| 任务控制台（任务列表） | 创建任务 | 创建通用任务或三类本地任务（文件整理/文档总结/repo 诊断）；API: `POST /tasks`、`POST /tasks/local/file-organization`、`POST /tasks/local/document-summary`、`POST /tasks/local/repo-diagnosis` |
| 任务控制台（任务列表） | 快速进入详情 | 点击任务进入任务详情；API: `GET /tasks/{task_id}` 或直接使用 `GET /tasks/{task_id}/detail` |
| 任务详情 | 任务概览 | 展示任务基础字段与当前阶段/节点/进度/风险；API: `GET /tasks/{task_id}/detail` |
| 任务详情 | 执行时间线与事件 | 展示事件列表（可分页/增量由前端策略决定）；API: `GET /tasks/{task_id}/events`（或使用 detail 内 `timeline`） |
| 任务详情 | Subagent 执行面板 | 展示 subagent 列表状态、当前动作、阻塞/报错等；API: `GET /subagents?task_id={uuid}&run_id={uuid}`（或使用 detail 内 `subagents`） |
| 任务详情 | HITL：等待输入 | 展示待回答问题并提交结构化输入；API: `GET /hitl/{task_id}/open-questions`、`POST /hitl/{task_id}/submit-input` |
| 任务详情 | HITL：等待审批 | 展示待审批请求并提交审批结果；API: `GET /hitl/{task_id}/approval-requests`、`POST /hitl/{task_id}/submit-approval` |
| 任务详情 | 控制动作 | 发送暂停/继续/停止/重试/回滚等控制动作（action_type 与后端 `ActionType` 枚举保持一致）；API: `POST /tasks/{task_id}/actions` |
| 任务详情 | 回滚点选择 | 拉取回滚点并触发 checkpoint 回滚；API: `GET /tasks/{task_id}/rollback-points`、`POST /checkpoints/{checkpoint_id}/rollback` |
| 任务详情 | 产物概览入口 | 展示本任务产物列表摘要并跳转结果中心；API: `GET /results?task_id={uuid}`（或使用 detail 内 `artifacts`） |
| Agents 面板 | Subagent 列表 | 按 task_id/run_id 展示 subagent 列表与状态；API: `GET /subagents?task_id={uuid}&run_id={uuid}` |
| Agents 面板 | Subagent 详情 | 查看单个 subagent 运行详情；API: `GET /subagents/{subagent_run_id}` |
| 结果中心 | 产物列表 | 按任务拉取 artifact 列表；API: `GET /results?task_id={uuid}` |
| 结果中心 | 产物详情与版本 | 查看 artifact 详情及版本列表；API: `GET /results/{artifact_id}`、`GET /results/{artifact_id}/versions` |
| 结果中心 | 产物回滚 | 对 artifact 执行版本回滚并记录原因与操作者；API: `POST /results/{artifact_id}/rollback` |

## 3. Core Process
你在 Web 控制台的核心流程如下：
1. 在「任务控制台」查看系统健康状态与任务列表，并按状态筛选运行中/等待输入/等待审批/失败/完成等任务。
2. 需要新任务时，在任务控制台选择任务类型并提交（通用任务或三类本地任务）。
3. 进入「任务详情」查看任务概览、事件时间线与 subagent 执行状态；若任务进入等待输入/等待审批，则在同页完成提交。
4. 当需要人工控制执行时，在任务详情发送控制动作；当需要恢复时，选择回滚点并触发 checkpoint 回滚。
5. 在「结果中心」查看该任务产物、版本演进，并在必要时对产物执行回滚。

```mermaid
graph TD
  A["任务控制台（任务列表）"] --> B["任务详情"]
  A --> C["结果中心"]
  B --> C
  B --> D["Agents 面板"]
  D --> B
```
