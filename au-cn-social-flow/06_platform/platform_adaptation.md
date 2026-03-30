# Platform Adaptation

任务：基于 `material_pack` 生成各平台可直接发布的产物，并归档为 `platform_assets`。

前置条件：

- `review_report.status = completed`
- `material_pack.path` 已存在
- `current_stage = platform_adaptation`

输入：

- `source_id`：`{{source_id}}`
- `material_pack`：`{{material_pack}}`
- `review_report`：`{{review_report}}`
- `project_profile`：`{{project_profile}}`
- `target_platforms`：`{{target_platforms}}`

支持的平台方向：

- 小红书图文
- 微信公众号短文
- 朋友圈长图文

输出：

- `platform_assets`
	- `platform_name`
	- `platform_title`
	- `platform_summary`
	- `platform_opening`
	- `platform_tags`
	- `cover_image_suggestion`
	- `caption_or_teaser`
	- `posting_notes`
	- `asset_path`
- `core_message_consistency`
- `platform_publish_checklist`

通过条件：

- 每个平台都有完整产物
- `core_message_consistency` 明确说明核心结论未被改写
- 产物已归档到 `packs/{{source_id}}/platform_assets.md`
- 只有 `platform_status = completed` 后，`current_stage` 才能进入 `ready_to_publish`

回退规则：

- 如果 `material_pack` 缺少必要文件，回退到 `05_output/material_pack_spec.md`
- 如果平台改写改变了主题结论，回退到本模块重写
- 如果发现上游内容存在事实风险，回退到 `04_review/review_checklist.md`

每个平台至少包含：

- `platform_name`
- `platform_title`
- `platform_summary`
- `platform_opening`
- `platform_tags`
- `cover_image_suggestion`
- `caption_or_teaser`
- `posting_notes`
- `asset_path`

说明：

- 平台适配只改表达方式，不改主题结论
- 小红书可更口语、更强开头吸引力
- 公众号可更完整、更稳重
- 朋友圈版本可更短、更直给
- 优先使用 `meta.md`、`summary` 和 `short_version_seed`，而不是重新压缩整篇正文
