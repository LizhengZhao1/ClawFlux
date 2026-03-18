# Manual Validation (Web Console MVP)

## 0. 前置条件

- 后端可启动并能访问 `GET /health`
- 本地 LLM（Ollama）已可用（仅影响任务真实执行效果）

## 1. 启动

后端：

```bash
make run
```

前端：

```bash
cd web
npm install
npm run dev
```

## 2. 验证闭环

1. 打开 Web 控制台，进入 `Chat` 页面
2. 选择 `file_organization`/`document_summary`/`repo_diagnosis`，填写 path 与 goal，创建任务
3. 跳转到 Task Detail，确认：
   - 任务头部字段正常
   - Timeline 能看到事件
   - Agent Panel 能看到 subagent 列表
4. 回到 Task Board，确认任务卡片状态分组正确
5. 若任务处于 `WaitingForInput`：在 Task Detail 的 HITL 区提交 input
6. 若任务处于 `WaitingForApproval`：在 Task Detail 的 Approval 区提交 approve/reject
7. 进入 Result Center，选择该任务，查看 artifacts 列表与详情
8. 触发 artifact rollback（填写 reason）并确认 Action 返回

