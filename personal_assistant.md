# 《Local AI Personal Assistant》产品需求文档 PRD v1.0

## 1. 文档信息

- **产品名称**：Local AI Personal Assistant
- **产品定位**：一个运行在本地的 AI 私人助手系统，用户通过聊天发起任务，通过任务面板管理执行，通过结果中心验收结果；系统可调度多个 subagent 并行在本地执行任务，并实时展示各自状态
- **版本**：v1.0
- **文档目标**：定义新方向下的产品定位、交互范式、系统能力、核心对象、任务流转与 MVP 范围，指导后续工程实现

***

## 2. 背景与机会

传统 AI 助手大多停留在“聊天问答”层面，即使具备 Agent 能力，用户也常常只能通过对话观察系统，缺乏对执行过程的可见性和控制力。另一方面，越来越多用户希望 AI 不只是回答问题，而是能直接在本地替自己完成实际工作，例如整理文件、读取本地文档、执行开发辅助任务、运行脚本、汇总结果等。

当前类似 OpenClaw 风格的本地 Agent 产品提供了“本地替你干活”的价值，但常见问题仍然包括：

1. 交互形式过于依赖聊天
2. 多 Agent 执行过程不可视
3. 任务状态、子任务状态、工具调用状态缺乏统一展示
4. 用户难以在关键节点介入、暂停、继续、批准或回滚
5. 结果与过程混在一起，不利于验收和追踪

因此，本产品希望构建一个更强的本地 AI 私人助手系统，让用户：

- 用聊天发起目标
- 用任务面板管理执行过程
- 用 Agent 面板观察多个 subagent 的实时状态
- 用结果中心查看和验收本地执行结果

***

## 3. 产品愿景

打造一个可在本地持续运行的 AI 私人助手操作系统，使用户像发消息一样发起任务，同时像操作系统一样管理多个 Agent 的并行执行，实时掌控每个 subagent 的状态、进度、阻塞点和结果输出。

***

## 4. 一句话定义

**Chat to start. Task board to manage. Multi-agent locally executes. Result center to accept.**

中文表达：

**聊天发起目标，任务面板管理执行，多 Agent 在本地协同干活，结果中心完成验收。**

***

## 5. 产品定位

本产品不是一个普通聊天机器人，也不是单一的 coding agent，而是一个：

**本地 AI 私人助手操作系统**

其核心特征包括：

- 本地执行优先
- 多 subagent 协同
- 任务管理优先于长对话
- 执行过程可视化
- 支持人工介入、暂停、继续、补料、回滚
- 结果与过程分离

***

## 6. 目标用户

### 6.1 核心用户

1. 希望 AI 在本地替自己执行任务的个人用户
2. 需要处理大量本地文件、文档、资料、脚本的知识工作者
3. 需要 AI 辅助进行本地开发、研究、整理、自动化操作的技术用户
4. 希望掌控 Agent 执行过程，而不仅仅依赖最终回复的高级用户

### 6.2 典型用户特征

- 不满足于纯聊天式交互
- 希望 AI 真正“干活”而不是只“建议”
- 关心每个 agent 当前在做什么
- 希望能同时调度多个子 Agent
- 需要在执行过程中人工干预或批准
- 需要本地执行结果可追溯、可回滚、可验收

***

## 7. 用户痛点

### 7.1 传统聊天助手的问题

- 只能通过聊天了解系统行为
- 看不到任务结构和执行分工
- 多步骤任务无法清楚追踪
- 无法高效控制执行过程
- 结果与聊天混杂，难以验证

### 7.2 本地 Agent 工具常见问题

- 工具调用过程不可视
- 多 Agent 分工不透明
- 本地文件操作风险高但缺乏明确审批
- 失败恢复能力弱
- 子任务状态缺乏统一管理面板

***

## 8. 核心设计原则

1. **聊天是入口，不是主界面**
2. **任务必须可视、可控、可追踪**
3. **多个 subagent 的状态必须显式展示**
4. **本地执行动作必须尽量结构化和可审计**
5. **结果验收必须独立于聊天过程**
6. **用户必须始终知道谁在做什么、做到哪一步、何时需要介入**
7. **本地高风险操作必须有明确确认或策略控制**

***

## 9. 交互范式

本产品采用四层交互模型。

### 9.1 Chat Layer：目标发起层

作用：

- 发起任务
- 补充意图
- 回答系统提问
- 发送控制指令

示例：

- 帮我整理 Downloads 文件夹
- 读取这个本地项目并总结架构
- 帮我检查这个 repo 的测试报错
- 把这些 markdown 文档汇总成一份周报

特点：

- 轻量
- 高效
- 自然语言友好
- 不承载完整执行过程展示

***

### 9.2 Task Layer：任务管理层

作用：

- 展示任务列表
- 展示任务当前阶段
- 展示任务状态
- 展示是否等待用户输入或批准
- 支持暂停、继续、取消、重试、回滚

特点：

- 任务为中心
- 支持结构化管理
- 是产品主界面之一

***

### 9.3 Agent Layer：Subagent 执行层

作用：

- 展示每个 subagent 的状态
- 展示当前动作
- 展示处理对象
- 展示阻塞点和产出
- 展示并行执行情况

特点：

- 多 Agent 状态透明
- 是本产品的核心差异化层

***

### 9.4 Result Layer：结果验收层

作用：

- 展示任务最终产物
- 展示变更结果
- 展示执行摘要
- 支持确认、驳回、导出、继续 refine

特点：

- 聚焦交付物
- 将结果与聊天、执行时间线解耦

***

## 10. 典型使用场景

### 10.1 文件整理任务

用户输入：

> 帮我整理 Downloads 文件夹，把截图、pdf、压缩包、安装包分类好。

系统行为：

- 创建任务
- 分派 File Agent 扫描目录
- 分派 Classifier Agent 判断文件分类
- 分派 Executor Agent 执行重命名和移动
- 在任务面板展示进度
- 对高风险操作请求确认
- 在结果中心展示变更结果和摘要

***

### 10.2 本地文档总结任务

用户输入：

> 读取这个文件夹里的 markdown 和 pdf，帮我总结项目现状和待办项。

系统行为：

- 创建任务
- Research Agent 读取文档
- Summarizer Agent 汇总内容
- Verifier Agent 检查输出质量
- 生成结果 artifact
- 在结果中心展示总结报告

***

### 10.3 本地开发辅助任务

用户输入：

> 帮我分析这个 repo，找出测试失败原因并给出修复建议。

系统行为：

- Coding Agent 读取 repo
- Terminal Agent 运行测试
- Error Analysis Agent 汇总失败点
- Verifier Agent 生成建议
- 任务面板展示各 agent 进展
- 结果中心输出诊断报告和候选 patch 建议

***

## 11. 产品目标

### 11.1 核心目标

1. 让用户以自然语言发起本地任务
2. 让系统可以调度多个 subagent 在本地执行
3. 让用户实时看到任务和 subagent 的执行状态
4. 让本地工具调用、执行进度、等待输入、错误恢复有统一承接方式
5. 让结果可追踪、可验收、可迭代

### 11.2 非目标

1. 不在 v1 中做通用桌面操作系统级自动化覆盖
2. 不在 v1 中支持无限种 Agent 自定义编排
3. 不在 v1 中追求复杂组织协作能力
4. 不在 v1 中构建重型 IDE 替代品
5. 不在 v1 中优先做移动端 App

***

## 12. MVP 范围

### 12.1 当前 MVP 主体

当前 MVP 优先聚焦后端 / runtime / 本地执行骨架，不优先做完整前端和移动端实现。

### 12.2 MVP 支持的任务类型建议

优先支持以下三类本地任务：

1. **文件整理与归类**
   - 目录扫描
   - 文件分类
   - 批量重命名
   - 移动和整理
2. **本地文档读取与总结**
   - 读取 txt / md / pdf
   - 提取关键信息
   - 生成摘要和待办
3. **本地开发辅助**
   - 读取 repo
   - 搜索代码
   - 执行测试或命令
   - 汇总错误和诊断结果

### 12.3 MVP 暂不包含

- 完整移动端 UI
- 桌面原生壳
- 通用电脑自动点击和 GUI 自动化
- 复杂插件生态
- 组织权限系统
- 大规模多用户协同

***

## 13. 信息架构

产品采用四个一级模块。

### 13.1 Chat

功能：

- 发起新任务
- 继续已有任务
- 补料
- 发送控制命令

***

### 13.2 Tasks

功能：

- 任务列表
- 任务详情
- 任务时间线
- 当前阶段
- 当前状态
- 回滚 / 重试 / 暂停入口

***

### 13.3 Agents

功能：

- subagent 列表
- subagent 实时状态
- 当前动作
- 当前处理对象
- agent 输出产物
- 阻塞点与等待输入

***

### 13.4 Results

功能：

- 执行结果列表
- 文件变更摘要
- 文档总结结果
- 开发辅助报告
- 版本与历史结果
- 验收与继续 refine

***

## 14. 核心页面设计

## 14.1 Chat 页面

### 页面目标

提供最低成本的任务发起入口。

### 页面元素

- 输入框
- 最近任务快捷入口
- 最近等待输入的任务提醒
- 常用任务模板
- 最近运行中的任务摘要

### 关键行为

- 用户输入目标后创建 Task
- 如果是执行型请求，则跳转任务详情
- 如果只是简单问答，可直接返回普通回复

***

## 14.2 Tasks 页面

### 页面目标

承接所有任务状态与操作入口。

### 任务列表分组

- Running
- Waiting for Input
- Waiting for Approval
- Paused
- Failed
- Completed
- Accepted
- Rolled Back

### 任务卡片字段

- task\_id
- 标题
- 类型
- 状态
- 当前阶段
- 当前节点
- 进度
- 风险等级
- 最近更新时间
- 是否等待用户输入
- 是否等待审批
- 是否有可回滚点
- 当前活跃 subagent 数

### 卡片操作

- 查看详情
- 暂停
- 继续
- 重试
- 回滚
- 查看结果

***

## 14.3 Task Detail 页面

### 页面目标

展示单任务的完整执行上下文。

### 页面结构

#### A. 任务头部

展示：

- 任务名称
- 任务目标
- 任务类型
- 当前状态
- 当前阶段
- 当前节点
- 风险等级
- 创建时间
- 最近更新时间

#### B. 执行时间线

展示关键事件：

- 任务创建
- 规划开始
- subagent 分配
- 工具调用
- checkpoint 创建
- 等待输入
- 等待审批
- 任务完成
- 任务失败
- 回滚完成

#### C. Agent Execution Panel

展示所有 subagent：

- agent 名称
- 角色
- 状态
- 当前动作
- 当前处理对象
- 进度
- 输出摘要
- 是否阻塞
- 最近更新时间

#### D. 本地操作预览区

展示本地执行动作摘要，例如：

- 将移动哪些文件
- 将运行哪些命令
- 将读取哪些目录或文件
- 哪些动作需要确认

#### E. 人工干预区

结构化承接：

- 缺失信息补料
- 风险确认
- 批准 / 驳回
- 继续 / 暂停 / 终止

#### F. 中间结果预览

展示当前已生成结果：

- 文件整理计划
- 文档总结草稿
- repo 诊断摘要
- 当前日志

#### G. 控制区

支持操作：

- Pause
- Resume
- Stop
- Retry
- Rollback
- Fork
- Approve
- Provide Input

***

## 14.4 Agents 页面

### 页面目标

将多 subagent 执行状态独立呈现。

### subagent 卡片字段

- subagent\_run\_id
- agent\_name
- role
- status
- current\_action
- assigned\_input
- output\_artifact\_count
- started\_at
- updated\_at
- need\_user\_input
- error\_message

### 页面价值

让用户明确知道：

- 系统当前有哪些 agent 在工作
- 每个 agent 负责什么
- 哪个 agent 卡住了
- 哪个 agent 已产出结果
- 哪个 agent 正在等待自己

***

## 14.5 Results 页面

### 页面目标

展示所有可验收结果。

### 结果类型

- 文件整理结果
- 文档总结结果
- 结构化报告
- 本地命令执行结果
- 开发辅助结果
- 历史版本结果

### 结果列表字段

- artifact\_id
- 所属任务
- 类型
- 版本号
- 更新时间
- 当前状态
- 结果摘要

### 验收操作

- Accept
- Reject
- Continue Refine
- Export
- Mark as Baseline

***

## 15. 核心对象模型

## 15.1 Task

表示一次用户发起的目标任务。

建议字段：

- task\_id
- title
- goal
- type
- status
- current\_stage
- current\_node
- progress
- risk\_level
- created\_at
- updated\_at

***

## 15.2 Run

表示某个 Task 的一次执行实例。

建议字段：

- run\_id
- task\_id
- thread\_id
- run\_status
- started\_at
- ended\_at
- resume\_from\_checkpoint\_id

***

## 15.3 SubAgentRun

表示某个 subagent 的执行实例。

建议字段：

- subagent\_run\_id
- parent\_task\_id
- parent\_run\_id
- agent\_name
- agent\_role
- status
- current\_step
- current\_action
- assigned\_input
- output\_artifact\_ids
- need\_user\_input
- error\_message
- started\_at
- updated\_at

***

## 15.4 Checkpoint

表示某个任务或运行时快照。

建议字段：

- checkpoint\_id
- run\_id
- node\_name
- state\_snapshot\_ref
- created\_at
- rollbackable

***

## 15.5 Artifact

表示执行过程中或最终生成的结果。

建议字段：

- artifact\_id
- task\_id
- run\_id
- artifact\_type
- version
- parent\_artifact\_id
- summary
- content\_ref
- status

***

## 15.6 Action

表示用户或系统发出的控制动作。

建议字段：

- action\_id
- task\_id
- run\_id
- actor
- action\_type
- payload
- created\_at

动作类型例如：

- pause
- resume
- stop
- rollback
- retry
- approve
- reject
- provide\_input

***

## 16. Subagent 角色设计

本产品中的 subagent 不是随意生成，而是有明确角色分工。

### 16.1 Planner Agent

职责：

- 理解用户目标
- 拆解任务
- 生成执行计划
- 识别需要哪些 subagent

***

### 16.2 File Agent

职责：

- 扫描本地目录
- 读取文件信息
- 执行重命名、移动、归档
- 返回文件操作结果

***

### 16.3 Research Agent

职责：

- 读取本地文档
- 提取信息
- 总结要点
- 生成结构化结果

***

### 16.4 Terminal Agent

职责：

- 运行本地命令
- 收集 stdout / stderr
- 汇总执行状态

***

### 16.5 Coding Agent

职责：

- 读取本地 repo
- 搜索代码
- 分析错误
- 生成 patch 建议

***

### 16.6 Verifier Agent

职责：

- 检查其他 agent 输出
- 判断是否满足任务目标
- 识别遗漏和风险
- 触发继续 refine 或结束

***

## 17. 工具能力范围

本地 AI 私人助手的核心能力依赖工具层。

### 17.1 文件类工具

- list\_directory
- read\_file
- write\_file
- rename\_file
- move\_file
- delete\_file（高风险）
- search\_text

### 17.2 命令类工具

- run\_command
- get\_command\_status
- stop\_command

### 17.3 文档类工具

- parse\_markdown
- parse\_text
- parse\_pdf
- extract\_summary

### 17.4 开发辅助类工具

- read\_repo
- search\_code
- run\_tests
- inspect\_logs

***

## 18. 任务状态机

### 18.1 任务主状态

- Draft
- Queued
- Running
- WaitingForInput
- WaitingForApproval
- Paused
- Failed
- RolledBack
- Completed
- Accepted
- Archived

### 18.2 执行子阶段

- Planning
- Analyzing
- Dispatching
- Executing
- Reviewing
- Finalizing
- Publishing

### 18.3 Subagent 状态

- Pending
- Running
- WaitingInput
- WaitingApproval
- Blocked
- Failed
- Completed
- Cancelled

***

## 19. 动态事件模型

系统中的关键动作应通过结构化事件表达。

### 19.1 任务事件

- task\_created
- task\_started
- stage\_changed
- task\_completed
- task\_failed
- task\_paused
- task\_resumed

### 19.2 subagent 事件

- subagent\_assigned
- subagent\_started
- subagent\_progress\_updated
- subagent\_waiting\_input
- subagent\_blocked
- subagent\_completed
- subagent\_failed

### 19.3 工具事件

- tool\_call\_started
- tool\_call\_completed
- tool\_call\_failed

### 19.4 恢复与回滚事件

- checkpoint\_created
- rollback\_requested
- rollback\_completed
- run\_resumed

### 19.5 结果事件

- artifact\_generated
- artifact\_version\_created
- result\_accepted
- refine\_started
- refine\_completed

***

## 20. 执行控制能力

系统必须支持以下控制能力：

### 20.1 暂停 / 继续

用户可以暂停整个任务，也可以继续运行中的任务。

### 20.2 等待输入 / 继续

当某个 agent 缺少信息时，系统进入等待输入状态，用户补料后继续执行。

### 20.3 审批 / 驳回

对于高风险本地动作，例如删除、批量移动、执行危险命令，必须有审批能力。

### 20.4 回滚

至少支持：

- Execution Rollback：恢复任务执行状态
- Artifact Rollback：恢复某个历史结果版本

### 20.5 重试 / 分叉

任务失败后可重试，也可从某个节点或 checkpoint 分叉形成新执行路径。

***

## 21. 结果模型与验收

结果中心中的 artifact 不仅仅是文本，而是泛化结果对象。

### 21.1 可能的 artifact 类型

- file\_operation\_plan
- file\_operation\_report
- document\_summary
- todo\_list
- repo\_analysis\_report
- test\_diagnosis\_report
- command\_execution\_report

### 21.2 验收原则

- 每个重要任务都应有结构化结果
- accepted artifact 不应被静默覆盖
- 新材料补充应生成新版本结果
- 用户可在结果中心决定接受、驳回或继续 refine

***

## 22. 技术实现建议（高层）

### 22.1 总体架构

- Chat 作为任务入口
- Backend 负责 Task / Run / SubAgentRun / Action / Artifact
- Orchestrator 负责任务拆分与 subagent 调度
- Tool Layer 负责本地文件、命令、文档与开发辅助能力
- Event Layer 负责时间线和状态更新
- Checkpoint Store 负责恢复与回滚
- Result Service 负责结果版本和验收

### 22.2 Runtime 核心能力

- 多 subagent 调度
- 本地工具调用抽象
- checkpoint / resume
- HITL
- timeline events
- result versioning

### 22.3 前端阶段建议

当前先不优先完整前端。MVP 先以后端、runtime、API 和轻量控制台为主。待 MVP 核心运行时稳定后，再进入前端阶段。

***

## 23. 成功指标

### 23.1 产品指标

- 任务创建成功率
- 任务完成率
- 多 subagent 任务完成率
- 平均任务时长
- 平均人工干预次数
- 回滚后恢复成功率
- 用户验收通过率

### 23.2 体验指标

- 用户能否快速知道当前有哪些 agent 在工作
- 用户能否快速知道哪个 agent 被阻塞
- 用户是否能在少量步骤内完成批准、补料、回滚
- 用户是否不再依赖翻聊天记录理解执行过程

***

## 24. 风险与挑战

### 24.1 本地执行风险

文件操作、命令执行等本地行为风险较高，必须做好审批、日志和回滚。

### 24.2 多 Agent 协调复杂度

subagent 越多，调度、冲突、状态同步和结果汇总越复杂。

### 24.3 状态模型复杂度

Task、Run、SubAgentRun、Checkpoint、Artifact、Action 同时存在，设计不清将导致系统混乱。

### 24.4 工具权限边界

本地工具能力越强，越需要清晰权限边界与安全策略。

***

## 25. 路线图建议

### Phase 1：Runtime MVP

- Task / Run / SubAgentRun 模型
- 本地工具抽象
- 多 subagent 调度骨架
- timeline / event
- checkpoint / resume
- result artifact

### Phase 2：轻量 Web 控制台

- Task 列表
- Task Detail
- Agent Panel
- Result Center
- 控制动作入口

### Phase 3：桌面壳 / 远程控制

- 桌面端壳
- 后续再考虑移动端远程控制

***

## 26. PRD 总结

Local AI Personal Assistant 的核心不是“会聊天”，而是“会在本地替用户干活，并且把执行过程透明地展示出来”。

其核心交互可以概括为四句话：

- **Chat 发起目标**
- **Task Board 管理任务**
- **Agent Panel 展示多个 subagent 状态**
- **Result Center 完成结果验收**

这使得产品从一个传统对话式 AI，升级成一个真正的本地 AI 私人助手操作系统。
