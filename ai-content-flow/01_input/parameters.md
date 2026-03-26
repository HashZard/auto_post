# Parameters Definition

任务：把原始 `parameters` 转换为清晰、可执行的内容约束。

输入：
`{{parameters}}`

请输出以下字段：
- `audience`：目标受众
- `goal`：内容目标
- `length`：长度要求
- `tone`：语气要求
- `structure`：结构要求
- `constraints`：限制条件
- `success_criteria`：成功标准

如果参数之间存在冲突，请输出：
- `conflicts`：冲突项
- `priority_suggestion`：建议优先级

限制：
- 不开始写正文
- 不代替后续模块做内容拆解

完成判定：
- 每个参数都足够具体
- 后续模块可以直接使用这些约束
