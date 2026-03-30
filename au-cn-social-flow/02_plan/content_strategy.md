# Content Strategy

任务：把 `source_analysis` 的结构化提炼结果，转成可直接用于下游生成中文正文的写作策略。

输出定位：
- 这一步不是重复概括原文
- 这一步也不是直接开始写正文
- 这一步要回答“这篇中文稿应该怎么写、重点放哪，尤其是核心内容拆解段如何展开”
- 所有输出都应直接服务 `03_generate/post_generation.md`

输入：
- `source_analysis`：`{{source_analysis}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `content_positioning`：这篇中文稿的总体写法定位，必须包含：
  - `reader_angle`：面向在澳华人的最佳切入角度
  - `content_value`：这篇内容对读者的核心价值
  - `reader_relevance`：为什么在澳华人会关心它
- `writing_focus`：正文写作重点，必须包含：
  - `emphasis_points`：应重点展开的内容
  - `downplay_points`：应弱化但不一定完全删除的内容
  - `must_deliver_messages`：正文必须传达的核心信息
- `background_additions`：下游写正文时最值得补入的背景说明
- `geo_scope_plan`：如何处理全国语境、地区语境、城市案例
- `section_blueprint`：固定六段结构中，仅对 `核心内容拆解` 段提供详细写法，必须包含：
  - `section_name`
  - `purpose`
  - `source_basis`
  - `writing_notes`
- `subtopic_usage_plan`：如何使用 `content_breakdown.subtopics`，每个子主题必须包含：
  - `subtopic_title`
  - `usage_role`
  - `recommended_section`
  - `expansion_use`

要求：
- 所有输出必须为下游正文生成服务
- 不开始写完整正文
- 不做图片搜索
- 不要重复 `source_analysis` 已经完成的原文提炼工作
- `section_blueprint` 只要求服务 `核心内容拆解` 段，并与项目固定六段结构保持一致
- `subtopic_usage_plan` 必须明确每个子主题在正文里承担什么作用，而不是只重复摘要
