# Task Breakdown

任务：基于主题定义和参数约束，拆解本次内容生成任务。

输入：
- `topic_definition`：`{{topic_definition}}`
- `parameter_definition`：`{{parameter_definition}}`

请输出以下字段：
- `task_goal`：本次任务的最终目标
- `content_outline`：内容大纲
- `section_questions`：每一部分需要回答的问题
- `key_points`：关键论点或信息块
- `generation_order`：建议生成顺序

限制：
- 不写完整正文
- 重点是拆解、排序和组织
- 保证结构能支撑后续内容生成

完成判定：
- 大纲完整
- 每部分职责明确
- 下游模块可以直接据此生成正文
