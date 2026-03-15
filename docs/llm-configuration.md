# LLM Configuration

## 配置项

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

## Provider 支持

- fake
- openai_stub

## 角色模型

若指定 LLM_PLANNER_MODEL 等角色字段，则对应角色优先使用。

适用角色：

- planner
- generator
- verifier
- summarizer
