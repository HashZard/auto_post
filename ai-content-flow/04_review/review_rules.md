# Review Rules

任务：审核内容是否达到交付标准，并决定是否回退修改。

输入：
- `styled_draft`：`{{styled_draft}}`
- `parameter_definition`：`{{parameter_definition}}`
- `image_plan`：`{{image_plan}}`

检查维度：
- 是否满足主题目标
- 是否满足参数约束
- 是否结构清晰
- 是否风格一致
- 是否存在重复、跳跃或空洞
- 图片策略是否与正文一致

请输出以下字段：
- `review_status`：通过 / 需修改
- `issues`：问题列表
- `revision_advice`：修改建议
- `route_back`：若需修改，返回哪个模块

判定规则：
- 信息缺失或结构问题，返回 `03_generate/content_generation.md`
- 表达或语气问题，返回 `03_generate/style_control.md`
- 输入定义问题，返回 `01_input/`

完成判定：
- 能明确给出“通过”或“需修改”
- 若需修改，回退路径明确
