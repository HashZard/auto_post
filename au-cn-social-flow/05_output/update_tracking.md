# Update Tracking

任务：在每个关键步骤完成后，更新 `tracking/content_pipeline.tsv`。

输入：
- `source_id`：`{{source_id}}`
- `completed_module`：`{{completed_module}}`
- `result_summary`：`{{result_summary}}`

请按以下规则更新：

## 完成 `01_input/source_analysis.md`
- `topic_analysis_status = in_progress` 或 `completed`
- `current_stage = source_analysis`

## 完成 `02_plan/content_strategy.md`
- `topic_analysis_status = completed`
- `current_stage = strategy_planning`

## 完成 `03_generate/post_generation.md`
- `rewrite_status = completed`
- `current_stage = post_generation`

## 完成 `03_generate/image_sourcing.md`
- `image_status = completed`
- `current_stage = image_sourcing`

## 完成 `04_review/review_checklist.md`
- 如果通过：`current_stage = platform_packaging`
- 如果不通过：`current_stage = blocked` 或回退对应模块

## 完成 `05_output/material_pack_spec.md`
- `material_pack_status = completed`
- `material_pack_path = packs/{{source_id}}`
- `current_stage = ready_to_publish`

## 完成 `06_platform/platform_adaptation.md`
- `platform_status = completed`
- `current_stage = ready_to_publish`

## 实际发布后
- `publish_status = published`
- `current_stage = published`

每次更新都必须同时写入：
- `updated_at`
- `notes`

要求：
- `notes` 用一句话概括本次完成内容
- 不要只更新一个字段，至少要同步更新阶段和时间
