# ADR 010: Web Console Structure

## Context

本项目 Phase 2 需要一个轻量但真实可用的 Web 控制台，用于验证四层交互范式，并严格对齐现有后端 API。

## Decision

- 新增 `web/` 目录，采用 React + TypeScript + Vite
- 通过 Vite dev proxy 将 `/api/*` 转发到后端，避免开发期 CORS 成本
- API 请求集中在 `web/src/api/*`，页面仅组合调用

## Consequences

- Web 控制台是 MVP 验证层，不追求复杂视觉
- 所有关键状态来自后端结构化字段，不在前端推断

