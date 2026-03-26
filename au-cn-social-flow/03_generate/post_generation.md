# Post Generation

任务：一次性生成标题、摘要、导语和完整中文正文。

输入：
- `source_analysis`：`{{source_analysis}}`
- `content_strategy`：`{{content_strategy}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `title_options`：3 到 5 个备选标题
- `recommended_title`：推荐标题
- `opening_hook`：开头导语
- `summary`：摘要
- `draft_post`：完整中文正文
- `key_takeaways`：核心结论
- `tag_suggestions`：标签建议
- `editor_notes`：人工微调说明

正文要求：
- 必须严格使用固定六段结构
- 必须采用客观介绍视角
- 必须优先使用全国语境表达
- 如果出现城市案例，必须明确它只是案例
- 不要写成翻译稿
- 不要写成英文学习贴

标题要求：
- 适合中文社交媒体
- 信息密度足够
- 不标题党
- 不写成英语课题目
