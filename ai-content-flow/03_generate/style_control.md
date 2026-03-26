# Style Control

任务：在不改变核心信息的前提下，调整内容表达风格。

输入：
- `draft`：`{{draft}}`
- `style_rules`：`{{style_rules}}`
或
- `tone`：`{{parameter_definition.tone}}`

请调整以下维度：
- 语气
- 节奏
- 句子密度
- 术语程度
- 可读性

请输出以下字段：
- `styled_draft`：风格调整版
- `style_notes`：调整说明
- `review_points`：仍需人工确认的表达点

限制：
- 不改变核心论点
- 不删除关键结构

完成判定：
- 内容信息不变
- 风格已符合参数要求
