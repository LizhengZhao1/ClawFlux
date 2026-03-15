# Local AI Personal Assistant - Agent 工作规则

本仓库面向 AI 协作开发，所有变更必须遵守以下规则。

## 基本职责

- 以 PRD 的四层交互范式为核心：Chat 发起、Task 管理、Agent Panel 展示、Result 验收
- 任何新能力必须放在正确的分层：API、Service、Domain、Repository、Workflow、Events、Schemas、Tools、Runtime
- 保持任务生命周期、阶段、回滚与审批能力为一等公民

## 目录边界

- app/api 只处理请求与响应，不包含业务逻辑
- app/services 处理业务规则与用例编排
- app/domain 定义核心实体与状态枚举
- app/workflows 负责任务编排与 LangGraph 接入边界
- app/repositories 处理持久化实现
- app/events 管理结构化事件模型
- app/schemas 定义 API 输入输出模型
- app/tools 管理本地工具抽象
- app/runtime 管理运行时状态

## 变更要求

- 任何新增字段必须先更新 domain 与 schema，并同步 docs/api-contracts.md
- 任何状态或阶段变更必须更新 app/domain/enums.py 与 docs/architecture.md
- 新增 API 必须在 docs/api-contracts.md 描述
- 涉及回滚语义的变更必须更新 docs/adr/002-rollback-strategy.md
- 涉及 subagent 或工具抽象的变更必须同步更新 docs/subagents.md 与 docs/local-tools.md

## 质量门槛

- 必须通过 make test 与 make lint
- 必须保持 README 的 Quick Start 可执行
- 禁止将关键状态塞进自由文本字段
- 不允许把 workflow 逻辑写入 API 路由
- 不允许在业务层直接调用本地文件/命令 API
