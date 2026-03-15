# Approval Model

## 目标

将本地高风险操作纳入审批流程。

## 类型

- 文件批量移动/重命名
- 运行本地命令
- 覆盖文件

## 语义

- need_user_input 表示缺少信息补料
- need_approval 表示需要明确批准

## 处理入口

- GET /hitl/{task_id}/open-questions
- GET /hitl/{task_id}/approval-requests
- POST /hitl/{task_id}/submit-input
- POST /hitl/{task_id}/submit-approval
