# Architecture

## 产品映射

Local AI Personal Assistant 由四层交互系统组成：

- Chat Layer：任务发起与补料
- Task Layer：任务执行可视化与控制
- Agent Layer：多 subagent 状态与动作展示
- Result Layer：产物验收与版本管理

系统核心对象为 Task、Run、SubAgentRun、Checkpoint、Artifact、Action，所有流程围绕任务生命周期、subagent 调度与回滚能力展开。

## 分层架构

- API 层（app/api）：只负责请求与响应
- Service 层（app/services）：业务规则与用例编排
- Domain 层（app/domain）：领域实体与状态枚举
- Repository 层（app/repositories）：持久化抽象
- Workflow 层（app/workflows）：任务编排与 LangGraph 接入边界
- Events 层（app/events）：结构化事件与推送
- Schemas 层（app/schemas）：API 输入输出模型
- LLM 层（app/llm）：模型调用抽象与 Provider
- Prompts（app/prompts）：Prompt 模板与版本化入口
- Tools（app/tools）：本地工具抽象
- Runtime（app/runtime）：运行时状态与 HITL 语义
- Web Console（web/）：MVP 验证层，围绕 Task/Agent/Result 展示与操作

## 任务生命周期

主状态：
Draft → Queued → Running → WaitingForInput → WaitingForApproval → Paused → Failed → RolledBack → Completed → Accepted → Archived

执行阶段：
Planning → Analyzing → Dispatching → Executing → Generating → Testing → Reviewing → Finalizing → Publishing

## 回滚结构

- Execution Rollback：恢复运行流状态
- Artifact Rollback：恢复产物版本
- Decision Rollback：撤销用户决策

## 扩展点

- WorkflowEngine 接口定义了 LangGraph 接入边界
- Event Bus 可替换为 WebSocket/SSE 推送
- Repository 可以切换为 SQLAlchemy/Postgres 实现
- LLMClient 抽象可替换 OpenAI/Anthropic/Mock Provider
- Web Console 通过 /api 代理或 CORS 访问后端 API，页面数据完全来自结构化接口
