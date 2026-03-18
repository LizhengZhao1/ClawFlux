# Local AI Personal Assistant (Runtime MVP)

本地 AI 私人助手运行时骨架，专注于 Chat 发起任务、Task 面板管理执行、Agent Panel 展示 subagent 状态、Result Center 验收结果。

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
make install
make run
```

API 地址: http://127.0.0.1:8000

## Web Console (MVP)

前端工程在 `web/`，用于验证主交互闭环（Chat Launcher / Task Board / Task Detail / Agent Panel / Result Center）。

```bash
cd web
npm install
npm run dev
```

默认通过 Vite 代理 `/api/*` 到后端（见 `web/.env.example`）。

## 核心能力边界

- Chat 只负责发起任务与补料
- Task 层负责可视化状态、阶段、节点与回滚
- Agent Panel 展示 subagent 状态与动作
- Result 层负责产物验收与版本管理
- Workflow 层为 LangGraph 等编排预留边界
- LLM 调用通过统一抽象层完成
- Prompt 统一管理与版本化
- 本地工具调用通过统一抽象层完成

## 常用命令

```bash
make install
make run
make test
make lint
make format
```

## 项目结构

```
app/
  api/             API 入口与路由
  core/            配置与设置
  db/              SQLAlchemy 基础设施
  domain/          领域模型与枚举
  events/          结构化事件模型
  llm/             LLM 抽象与 Provider
  prompts/         Prompt 模板管理
  runtime/         运行时状态与 HITL
  tools/           本地工具抽象
  repositories/    持久化抽象与实现
  schemas/         API 输入输出 schema
  services/        业务服务层
  workflows/       工作流编排层
docs/              架构与约束文档
tests/             单元与集成测试
web/               轻量 Web 控制台
```

## API 示例

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"PRD -> Checklist","goal":"Refine checklist","type":"prd"}'
```

```bash
curl http://127.0.0.1:8000/health
```

```bash
curl http://127.0.0.1:8000/tasks
```

```bash
curl http://127.0.0.1:8000/tasks/{task_id}/detail
```

```bash
curl http://127.0.0.1:8000/subagents?task_id={task_id}
```

```bash
curl http://127.0.0.1:8000/hitl/{task_id}/open-questions
```

## LLM 配置

在 .env 中配置以下变量：

- MAOS_LLM_PROVIDER
- MAOS_LLM_MODEL
- MAOS_LLM_API_KEY
- MAOS_LLM_BASE_URL
- MAOS_LLM_TIMEOUT_SECONDS
- MAOS_LLM_TEMPERATURE
- MAOS_LLM_MAX_TOKENS
- MAOS_LLM_PLANNER_MODEL
- MAOS_LLM_GENERATOR_MODEL
- MAOS_LLM_VERIFIER_MODEL
- MAOS_LLM_SUMMARIZER_MODEL
