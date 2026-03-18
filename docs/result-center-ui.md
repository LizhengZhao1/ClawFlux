# Result Center UI (MVP)

Result Center 用于验证「结果独立验收」理念：结果不与 Timeline 混为一体。

## 页面结构

- 选择 task
- artifacts 列表
- artifact 详情页（包含 versions）
- artifact rollback

## 字段对齐

artifact 列表/详情字段来自 `ArtifactResponse`：

- `artifact_type`, `version`, `status`, `summary`, `content_ref`, `updated_at`（如后端未来补齐）

## API 映射

- 列表：`GET /results?task_id={uuid}`
- 详情：`GET /results/{artifact_id}`
- versions：`GET /results/{artifact_id}/versions`
- rollback：`POST /results/{artifact_id}/rollback`

说明：Accept/Reject/Refine 等验收动作目前后端无对应 API，因此 Web 控制台中以禁用按钮呈现。

