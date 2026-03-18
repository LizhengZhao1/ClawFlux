# ADR 011: UI Maps to Runtime Contracts

## Context

Web 控制台的价值在于让你以结构化视角理解任务、subagent、结果与人工介入。若 UI 自行拼接状态，将破坏可验证性。

## Decision

- Task Board、Task Detail、Agent Panel、Result Center 的展示字段严格来自 `docs/api-contracts.md` 中的 schema
- 若页面需要但契约缺字段，先补齐后端 schema 与 API 文档，再接入前端

## Changes

- TaskSummaryResponse 增加 `active_subagent_count`，用于 Task Board 直接展示活跃 agent 数

