# Post Generation

任务：基于 `source_analysis` 和 `content_strategy`，一次性产出标题、摘要、标准版正文和短版提炼结果，供素材包和平台适配使用。

前置条件：

- `source_analysis` 已完成
- `content_strategy` 已完成

输入：

- `source_analysis`：`{{source_analysis}}`
- `content_strategy`：`{{content_strategy}}`
- `project_profile`：`{{project_profile}}`

输出：

- `post_generation`
	- `title_options`
	- `recommended_title`
	- `opening_hook`
	- `summary`
	- `draft_post`
	- `short_version_seed`
	- `key_takeaways`
	- `tag_suggestions`
	- `editor_notes`

正文要求：

- 必须严格使用固定六段结构
- `核心内容拆解` 段必须严格遵循 `content_strategy.section_blueprint`
- 必须参考 `content_strategy.subtopic_usage_plan` 安排各个子主题在 `核心内容拆解` 段中的位置和作用
- 必须使用 `source_analysis.content_breakdown.theme.summary` 作为全文主题基底
- `核心内容拆解` 段必须从 `source_analysis.content_breakdown.subtopics` 中提取正文主干内容
- 可结合 `background_additions` 与各子主题的 `expansion_use` 进行扩写
- 必须采用客观介绍视角
- 必须优先使用全国语境表达
- 如果出现城市案例，必须明确它只是案例
- `source_analysis.discardable_elements` 中的内容默认不进入正文
- 标准版正文建议控制在 `900` 到 `1400` 字
- 如果主题复杂导致超出建议区间，应在 `editor_notes` 中说明原因
- 缩写、机构简称、赛事名称或重要专有名词在首次出现时，应在中文后用括号补充英文全称
- 同一术语在后文重复出现时，不必重复标注英文全称
- 不要写成翻译稿
- 不要写成英文学习贴
- 不要脱离 `must_deliver_messages` 自行重组主题重点

短版要求：

- `short_version_seed` 供 `06_platform/platform_adaptation.md` 使用
- 建议控制在 `120` 到 `220` 字
- 必须保留核心结论、场景感和一条可直接作为开头的句子
- 不要简单截断标准版正文

标题要求：

- 适合中文社交媒体
- 信息密度足够
- 不标题党
- 不写成英语课题目

通过条件：

- `title_options`、`recommended_title`、`summary`、`draft_post`、`short_version_seed` 字段齐全
- 标准版正文满足六段结构
- `short_version_seed` 能独立表达核心价值
- `editor_notes` 对超长、难点或风险有必要说明

回退规则：

- 如果 `section_blueprint` 不完整，回退到 `02_plan/content_strategy.md`
- 如果主题重点和 `source_analysis` 偏离，回退到 `01_input/source_analysis.md`

说明：

- 本模块负责产出标准正文和短版种子，不做图片搜索和平台改写
- `06_platform/platform_adaptation.md` 应优先消费 `short_version_seed`，而不是重新压缩整篇正文
