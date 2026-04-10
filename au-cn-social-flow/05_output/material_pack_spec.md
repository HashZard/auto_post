# Material Pack Spec

任务：将已通过审核的结果整理成固定素材包，并输出 `material_pack` 供平台适配使用。

前置条件：

- `review_report.status = completed`
- `post_generation` 和 `image_sourcing` 已稳定
- `source_id` 已确定

输入：

- `source_id`：`{{source_id}}`
- `post_generation`：`{{post_generation}}`
- `image_sourcing`：`{{image_sourcing}}`
- `review_report`：`{{review_report}}`

输出：

- `material_pack`
	- `path`
	- `schema_version`
	- `required_files`
	- `review_status`
	- `completion_notes`

目标目录：

- `packs/{{source_id}}/`

上游落盘约定：

- `workflow_outputs.md` 可并存，用于保存结构化中间结果，但不算素材包必需文件
- `post.md` 可能已由 `post_generation` 写出；本阶段应校验并刷新为最新 `draft_post`
- `image_plan.md` 可能已由 `image_sourcing` 写出；本阶段应校验并刷新为最新图片方案
- `notes.md` 可能已由 `review_checklist` 写出；本阶段应校验并对齐最新 `review_report`
- 不要通过 `git` 历史、已删除文件或其他 `source_id` 的 pack 推断当前素材包内容

必须生成以下文件：

## `post.md`

- 保存 `draft_post`
- 不混入大段 tracking 信息
- 如果文件已存在，用当前 `post_generation.draft_post` 覆盖刷新

## `meta.md`

固定字段：

- `schema_version`
- `source_id`
- `recommended_title`
- `alternative_titles`
- `summary`
- `short_version_seed`
- `publish_cadence`
- `target_audience`
- `platform_fit`
- `tags`
- `content_angle`

## `image_plan.md`

固定字段：

- `image_topics`
- `english_search_queries`
- `candidate_images`
- `selected_images`
- `license_notes`
- `image_notes`

说明：

- `image_plan.md` 必须直接沿用 `image_sourcing` 的字段名
- `selected_images` 必须与 `images/README.md` 中的登记信息一一对应
- 如果文件已存在，用当前 `image_sourcing` 覆盖刷新

## `notes.md`

建议结构：

- `# review_summary`
- `# issues`
- `# manual_follow_ups`
- `# publishing_risks`
- `# revision_history`
- 内容必须可追溯到当前 `review_report`

## `images/README.md`

必须记录：

- `selected_images_registry`
- `candidate_images_registry`
- `license_summary`
- `download_status`

补充说明：

- `images/` 目录建议用于存放已下载图片
- 如果暂未下载，也必须在 `images/README.md` 中写明 `pending_download`
- `platform_assets.md` 由 `06_platform/platform_adaptation.md` 生成，不是 `material_pack` 完成门槛

通过条件：

- `post.md`、`meta.md`、`image_plan.md`、`notes.md`、`images/README.md` 已存在
- `meta.md` 包含 `schema_version`
- `image_plan.md` 字段名与 `image_sourcing` 一致
- `notes.md` 能追溯 `review_report` 的结论
- `images/README.md` 能对应 `selected_images`；未下载的图片要明确写出 `pending_download`
- `material_pack.path` 指向 `packs/{{source_id}}`

回退规则：

- 如果 `review_report.status` 不是 `completed`，回退到 `04_review/review_checklist.md`
- 如果 `image_plan.md` 字段与 `image_sourcing` 不一致，回退到 `03_generate/image_sourcing.md`
- 如果 `meta.md` 缺少 `schema_version` 或 `short_version_seed`，回退到 `03_generate/post_generation.md`

说明：

- `material_pack_status = completed` 只表示固定素材包已齐，不代表已经完成平台适配
- `ready_to_publish` 仅在 `platform_status = completed` 后使用
