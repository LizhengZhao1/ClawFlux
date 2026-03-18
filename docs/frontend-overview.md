# Frontend Overview (Web Console MVP)

本目录描述 `web/` 轻量 Web 控制台：它是 Phase 2 的验证层，用于验证「Chat 发起目标 → Task Board 管理 → Agent Panel 透明化 → Result Center 验收」的最小闭环。

## 技术栈

- React + TypeScript + Vite
- Tailwind CSS（轻量样式系统）
- axios（API client）
- react-router-dom（路由）

## 运行方式

1. 启动后端（FastAPI），默认 `http://127.0.0.1:8000`
2. 启动前端：

```bash
cd web
npm install
npm run dev
```

## 环境变量

`web/.env.example`：

- `VITE_API_BASE_URL=/api`：前端统一使用 `/api` 前缀
- `VITE_BACKEND_URL=http://127.0.0.1:8000`：Vite 开发代理目标

Vite 开发时会将 `/api/*` 代理到后端，因此本地开发无需额外 CORS 配置。

## API 对齐原则

- 页面展示字段与交互按钮必须来自后端结构化字段与接口响应，不在前端猜测任务状态
- 所有请求集中在 `web/src/api/*`，页面只组合调用

