# Engineering Constraints

## 结构约束

- API 层不得包含业务逻辑
- Workflow 编排必须通过 app/workflows 接口
- 状态与阶段只能在 app/domain/enums.py 定义
- 任何新增 API 必须同步更新 docs/api-contracts.md

## 数据建模约束

- Task、Run、Checkpoint、Artifact、Action 为核心实体
- 关键状态使用 enum，不得放入自由文本
- 可回滚能力必须体现在 Checkpoint 与 Rollback API

## 交互约束

- Chat 只负责发起与补料
- Task Dashboard 承载任务状态与控制
- Result Center 负责验收与版本化结果
- LLM 调用必须经过 app/llm 抽象层
- Prompt 必须通过 app/prompts 统一管理
- 本地工具调用必须经过 app/tools 抽象层
- SubAgentRun 必须显式建模并可查询

## 质量约束

- 必须通过 make test 与 make lint
- 所有新增字段必须有 schema 与 domain 对应
- 不允许把所有逻辑堆叠在一个文件
