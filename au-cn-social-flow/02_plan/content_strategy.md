# Content Strategy

任务：把源文分析结果转成可执行的中文内容策略。

输入：
- `source_analysis`：`{{source_analysis}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `reader_angle`：面向在澳华人的最佳切入角度
- `cultural_value`：这篇内容体现了什么澳洲文化或社会特点
- `reader_relevance`：为什么在澳华人会关心它
- `background_context`：需要补充的背景说明
- `reader_questions`：读者可能会问的问题
- `geo_scope_notes`：哪些内容写全国语境，哪些只能保留地区语境
- `post_structure`：六段结构下每段写什么
- `section_goals`：每段目标
- `key_messages`：必须传达的核心信息
- `expansion_slots`：最适合补充背景信息的位置

要求：
- 所有输出必须为下游正文生成服务
- 不开始写完整正文
- 不做图片搜索
