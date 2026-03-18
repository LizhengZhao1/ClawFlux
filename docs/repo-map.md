# Repo Map

```
app/
  api/
    dependencies.py        API 依赖与单例实例
    routes/
      health.py            健康检查
      tasks.py             任务创建与查询
      results.py           结果列表
      checkpoints.py       回滚入口
  core/
    config.py              配置读取
  db/
    base.py                SQLAlchemy Base
    session.py             数据库连接
  domain/
    enums.py               任务状态、阶段、动作枚举
    models.py              Task/Run/Checkpoint/Artifact/Action
  events/
    models.py              事件模型
    bus.py                 Event Bus
  runtime/
    state.py               运行时状态模型
    repository.py          运行时状态仓储
  llm/
    base.py                LLM 抽象接口
    factory.py             Provider 选择与角色配置
    providers/
      fake.py              Fake LLM Provider
      openai_stub.py       OpenAI 兼容骨架
  prompts/
    templates/
      planner.txt          Planner Prompt
      verifier.txt         Verifier Prompt
      artifact_summarizer.txt  Artifact Summarizer Prompt
      file_classification.txt  File 分类 Prompt
      document_summarizer.txt  文档总结 Prompt
      repo_diagnosis.txt       Repo 诊断 Prompt
  tools/
    base.py                Tool 抽象接口
    models.py              Tool 请求与结果模型
    fake.py                Fake Tool Provider
    local.py               Local Tool Provider
  repositories/
    base.py                仓储接口
    in_memory.py           内存实现
  schemas/
    common.py              API BaseModel
    task.py                Task schema
    run.py                 Run schema
    checkpoint.py          Checkpoint schema
    artifact.py            Artifact schema
    action.py              Action schema
    event.py               Event schema
    task_detail.py         Dashboard/Detail schema
    subagent.py            SubAgent schema
    local_task.py          Local Task schema
    hitl.py                HITL schema
  services/
    task_service.py        任务用例
    task_query_service.py  任务查询用例
    action_service.py      Action 处理用例
    event_service.py       事件记录用例
    result_service.py      结果用例
    rollback_service.py    回滚用例
    workflow_service.py    最小执行链路
    subagent_service.py    Subagent 用例
    hitl_service.py        HITL 用例
  workflows/
    interfaces.py          编排接口边界
    orchestrator.py        Stub workflow
    subagent_orchestrator.py Subagent 编排
docs/
tests/
web/
  src/
    api/                  前端 API client（对齐 docs/api-contracts.md）
    pages/                Chat/Tasks/Agents/Results 页面
    components/           轻量 UI 组件与 Task Detail 子组件
  vite.config.ts          本地开发代理 /api -> 后端
```
