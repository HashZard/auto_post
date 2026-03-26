# Material Pack Spec

任务：将审核通过的结果整理为固定格式的素材包。

输入：
- `source_id`：`{{source_id}}`
- `post_generation`：`{{post_generation}}`
- `image_sourcing`：`{{image_sourcing}}`
- `review_result`：`{{review_result}}`

目标目录：
- `packs/{{source_id}}/`

必须生成以下文件：

## `post.md`
固定结构：
- `# {{recommended_title}}`
- 开头导语
- `## 主题背景`
- `## 核心内容拆解`
- `## 对在澳华人的关联说明`
- `## 结尾总结`

## `meta.md`
固定字段：
- `source_id`
- `recommended_title`
- `alternative_titles`
- `summary`
- `publish_cadence`
- `target_audience`
- `platform_fit`
- `tags`
- `content_angle`

## `image_plan.md`
固定字段：
- `visual_direction`
- `image_slots`
- `search_keywords_zh`
- `search_keywords_en`
- `source_priority`
- `selected_images`
- `license_notes`
- `image_notes`

## `notes.md`
固定结构：
- `# 人工复核点`
- `# 待补充信息`
- `# 发布前检查项`

## `images/`
要求：
- 保存候选或最终图片文件

## `images/README.md`
每张图片都必须记录：
- 文件名
- 用途
- 来源页
- 原图地址
- 授权
- 是否需要署名
- 备注

要求：
- 文件名必须稳定
- 字段名必须稳定
- 同一类信息不要散落在多个文件里
