# Status Legend

## 通用状态值

- `pending`：未开始
- `in_progress`：进行中
- `completed`：已完成
- `blocked`：受阻
- `skipped`：跳过
- `needs_review`：待人工确认或待复审

## 阶段结果值

- `passed`：上一阶段达到进入下一阶段的条件
- `needs_rework`：上一阶段需要回退修改
- `blocked`：当前流程被阻断
- 空值：尚未形成阶段结论

## 字段说明

### `source_fetch_status`

- 含义：英文原文是否已抓取并可用
- 推荐值：`pending` / `completed` / `blocked`

### `source_analysis_status`

- 含义：`01_input/source_analysis.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `strategy_status`

- 含义：`02_plan/content_strategy.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `rewrite_status`

- 含义：`03_generate/post_generation.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `image_status`

- 含义：`03_generate/image_sourcing.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `review_status`

- 含义：`04_review/review_checklist.md` 的审核结果
- 推荐值：`pending` / `needs_review` / `completed` / `blocked`

### `material_pack_status`

- 含义：`05_output/material_pack_spec.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `platform_status`

- 含义：`06_platform/platform_adaptation.md` 是否完成
- 推荐值：`pending` / `in_progress` / `completed` / `blocked`

### `publish_status`

- 含义：是否已实际发布
- 推荐值：`pending` / `scheduled` / `published`

### `current_stage`

- 含义：下一步待处理的主阶段
- 允许值：
  - `source_ready`
  - `source_analysis`
  - `content_strategy`
  - `post_generation`
  - `image_sourcing`
  - `review_checklist`
  - `material_pack_spec`
  - `platform_adaptation`
  - `ready_to_publish`
  - `published`
  - `blocked`

### `stage_result`

- 含义：刚完成阶段的结果
- 推荐值：`passed` / `needs_rework` / `blocked` / 空

## 判定建议

- 已完成 `post_generation`，且已有 `post.md` 与对应 `workflow_outputs.md`，但尚未开始找图：`rewrite_status = completed`，`image_status = pending`，`current_stage = image_sourcing`
- 已开始整理候选图但尚未完成 `image_sourcing`：`image_status = in_progress`
- `只到正文` 时只要求存在 `workflow_outputs.md` 与 `post.md`；不要求 `meta.md`、`image_plan.md`、`notes.md`、`images/README.md`
- 已有 `post.md`、`meta.md`、`image_plan.md`、`notes.md`、`images/README.md`，且 `image_plan.md` 与 `images/README.md` 的字段和登记已能对应：可以判为 `material_pack_status = completed`，但不代表可直接发布
- 素材包做完但还没转小红书或公众号版本：`platform_status = pending`
- 已经定好发布日期但没发：`publish_status = scheduled`
- 已经发出：`publish_status = published`
- 已完成 `source_analysis` 但还没产出写作蓝图：`source_analysis_status = completed`，`strategy_status = pending`
- 已完成 `source_analysis` 和 `content_strategy`：两项状态都应写成 `completed`
- 审核要求回退时：`review_status = needs_review`，`stage_result = needs_rework`，并把 `current_stage` 写成 `rework_target`
