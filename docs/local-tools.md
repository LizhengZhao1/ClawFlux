# Local Tools

## 目标

统一本地工具抽象，禁止业务层直接调用文件/命令接口。

## 工具类别

### 文件类
- list_directory
- read_file
- write_file
- rename_file
- move_file
- search_text

### 命令类
- run_command
- get_command_status
- stop_command

### 文档类
- parse_markdown
- parse_text
- parse_pdf

### 开发辅助类
- read_repo
- search_code
- run_tests
- inspect_logs

## 审批语义

高风险工具应返回 requires_approval=true，由 HITL 层处理。
