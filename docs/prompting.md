# Prompting

## 目标

统一管理 Prompt 模板，避免散落在业务代码中。

## 目录结构

- app/prompts/templates/planner.txt
- app/prompts/templates/verifier.txt
- app/prompts/templates/artifact_summarizer.txt
- app/prompts/templates/file_classification.txt
- app/prompts/templates/document_summarizer.txt
- app/prompts/templates/repo_diagnosis.txt

## 使用方式

通过 app/prompts.get_prompt(name) 读取模板内容。

## 约束

- 新增 Prompt 必须放入 templates 目录
- Prompt 变更需同步更新相关 workflow 行为
