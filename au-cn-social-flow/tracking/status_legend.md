# Status Legend

## 通用状态值

- `pending`：未开始
- `in_progress`：进行中
- `completed`：已完成
- `blocked`：受阻
- `skipped`：跳过
- `needs_review`：待人工确认

## 字段说明

### `source_fetch_status`
- 含义：英文原文是否已抓取并可用
- 推荐值：`pending` / `completed` / `blocked`

### `topic_analysis_status`
- 含义：源文分析、客观化处理、内容策略是否完成
- 推荐值：`pending` / `in_progress` / `completed`

### `rewrite_status`
- 含义：中文正文是否生成完成
- 推荐值：`pending` / `in_progress` / `completed` / `needs_review`

### `image_status`
- 含义：图片搜索、下载、授权记录是否完成
- 推荐值：`pending` / `in_progress` / `completed`

### `platform_status`
- 含义：是否已经针对具体平台完成发布准备
- 推荐值：`pending` / `in_progress` / `completed`

### `publish_status`
- 含义：是否已实际发布
- 推荐值：`pending` / `scheduled` / `published`

### `material_pack_status`
- 含义：独立素材包是否整理完成
- 推荐值：`pending` / `in_progress` / `completed`

### `current_stage`
- 含义：当前整体卡在哪个环节
- 推荐值：
  - `source_ready`
  - `source_analysis`
  - `strategy_planning`
  - `post_generation`
  - `image_sourcing`
  - `review`
  - `platform_packaging`
  - `ready_to_publish`
  - `published`
  - `blocked`

## 判定建议

- 已有完整 `post.md` 但无图片下载记录：`rewrite_status = completed`，`image_status = pending`
- 已有 `post.md`、`meta.md`、`image_plan.md`、`notes.md`、`images/README.md`：`material_pack_status = completed`
- 素材包做完但还没转小红书或公众号版本：`platform_status = pending`
- 已经定好发布日期但没发：`publish_status = scheduled`
- 已经发出：`publish_status = published`
