# Agent Context

## 产品定位

Local AI Personal Assistant 是本地任务操作系统，不是普通聊天机器人。核心是任务过程管理、多 subagent 协同与结果验收。

## MVP 重点

- Chat 发起任务
- Task Dashboard 显示状态、阶段、节点与回滚
- Agent Panel 展示 subagent 状态与动作
- Result Center 验收产物

## 关键对象

- Task：任务主体
- Run：一次执行
- SubAgentRun：子任务执行
- Checkpoint：回滚点
- Artifact：结果产物
- Action：控制动作

## 协作原则

- 任何需求必须先映射到 Task/Run/SubAgentRun/Checkpoint/Artifact/Action
- API 层只做 I/O，业务放在 Service
- 编排逻辑放在 Workflow，预留 LangGraph 接入
- 本地工具调用只能通过 app/tools 抽象层
- LLM 调用只能通过 app/llm 抽象层
- Prompt 统一从 app/prompts 获取
