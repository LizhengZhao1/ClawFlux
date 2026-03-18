# Done 标准

- 项目结构完整且分层清晰
- FastAPI 可启动并提供 health 接口
- Task/Result/Rollback API 存在且可访问
- 领域模型与 schema 同步
- 文档体系完整且彼此一致
- Makefile 提供 install/run/test/lint/format
- 单元与集成测试可运行
- LLM 抽象与 Fake Provider 可用
- Prompt 模板可加载
- Task Detail/Dashboard/Timeline 接口可返回结构化数据
- SubAgentRun 模型与 Agent Panel 接口可用
- 本地工具抽象存在且可测试
- 三类本地任务闭环可运行（含 dry-run/审批语义）
- 已提供轻量 Web 控制台（Chat Launcher/Task Board/Task Detail/Agent Panel/Result Center）并打通核心 API 闭环
