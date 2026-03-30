# Update Tracking

任务：在每个主阶段完成后，更新 `tracking/content_pipeline.tsv`，使状态字段、`current_stage`、`stage_result` 和备注保持一致。

输入：

- `source_id`：`{{source_id}}`
- `completed_module`：`{{completed_module}}`
- `result_summary`：`{{result_summary}}`
- `review_report`：`{{review_report}}`
- `material_pack`：`{{material_pack}}`

输出：

- 更新 `tracking/content_pipeline.tsv` 对应行的状态字段、`current_stage`、`stage_result`、`updated_at` 和 `notes`

字段约定：

- `current_stage` 表示下一步待处理的主阶段；终态时使用 `ready_to_publish`、`published` 或 `blocked`
- `stage_result` 表示刚完成阶段的结果，可写 `passed`、`needs_rework`、`blocked` 或留空
- 每次更新至少同步写入 `current_stage`、`stage_result`、`updated_at` 和 `notes`

## 完成源文抓取

- `source_fetch_status = completed`
- `current_stage = source_analysis`
- `stage_result = passed`

## 完成 `01_input/source_analysis.md`

- `source_analysis_status = completed`
- `current_stage = content_strategy`
- `stage_result = passed`

## 完成 `02_plan/content_strategy.md`

- `strategy_status = completed`
- `current_stage = post_generation`
- `stage_result = passed`

## 完成 `03_generate/post_generation.md`

- `rewrite_status = completed`
- `current_stage = image_sourcing`
- `stage_result = passed`

## 完成 `03_generate/image_sourcing.md`

- 前提：`rewrite_status` 必须已经是 `completed`
- `image_status = completed`
- `current_stage = review_checklist`
- `stage_result = passed`

## 完成 `04_review/review_checklist.md`

- 如果 `review_report.status = completed`：
	- `review_status = completed`
	- `current_stage = material_pack_spec`
	- `stage_result = passed`
- 如果 `review_report.status = needs_review`：
	- `review_status = needs_review`
	- `current_stage = {{review_report.rework_target}}`
	- `stage_result = needs_rework`
- 如果 `review_report.status = blocked`：
	- `review_status = blocked`
	- `current_stage = blocked`
	- `stage_result = blocked`

## 完成 `05_output/material_pack_spec.md`

- `material_pack_status = completed`
- `material_pack_path = packs/{{source_id}}`
- `current_stage = platform_adaptation`
- `stage_result = passed`

## 完成 `06_platform/platform_adaptation.md`

- `platform_status = completed`
- `current_stage = ready_to_publish`
- `stage_result = passed`

## 实际发布后

- `publish_status = published`
- `current_stage = published`
- `stage_result = passed`

要求：

- `notes` 用一句话概括本次完成内容
- 不要只更新一个字段，至少要同步更新阶段、结果和时间
- 不要再使用 `strategy_planning`、`review`、`platform_packaging` 这些旧阶段值
