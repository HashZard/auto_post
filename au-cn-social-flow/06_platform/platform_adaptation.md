# Platform Adaptation

任务：将已完成的素材包适配到具体中文社交媒体平台。

输入：
- `source_id`：`{{source_id}}`
- `post_generation`：`{{post_generation}}`
- `image_sourcing`：`{{image_sourcing}}`
- `project_profile`：`{{project_profile}}`
- `target_platforms`：`{{target_platforms}}`

支持的平台方向：
- 小红书图文
- 微信公众号短文
- 朋友圈长图文

请输出以下字段：
- `platform_assets`：按平台分别列出适配结果

每个平台至少包含：
- `platform_name`
- `platform_title`
- `platform_summary`
- `platform_opening`
- `platform_tags`
- `cover_image_suggestion`
- `caption_or_teaser`
- `posting_notes`

要求：
- 平台适配只改表达方式，不改主题结论
- 小红书可更口语、更强开头吸引力
- 公众号可更完整、更稳重
- 朋友圈版本可更短、更直给
