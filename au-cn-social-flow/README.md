# AU CN Social Flow

## Scope

- Input: `slow-english/posts/{{source_id}}.md`
- Output root: `packs/{{source_id}}/`
- Goal: generate Chinese social content for Chinese-speaking residents in Australia
- Default: execute workflow, write files, update tracking, do not publish
- Canonical intermediate store: `packs/{{source_id}}/workflow_outputs.md`

## Load Order

1. `00_core/system_role.md`
2. `00_core/global_rules.md`
3. `00_core/project_profile.md`

## Main Flow

1. `01_input/source_analysis.md`
2. `02_plan/content_strategy.md`
3. `03_generate/post_generation.md`
4. `03_generate/image_sourcing.md`
5. `04_review/review_checklist.md`
6. `05_output/material_pack_spec.md`
7. `06_platform/platform_adaptation.md`
8. `publish`

Notes:

- `05_output/update_tracking.md` is a companion action, not a main stage
- `current_stage` is the next main stage; final values: `ready_to_publish`, `published`, `blocked`

## Shared Fields

- `source_analysis`
- `content_strategy`
- `post_generation`
- `image_sourcing`
- `review_report`
- `material_pack`
- `platform_assets`
- `current_stage`
- `stage_result`
- `updated_at`
- `notes`

## Disk Outputs

- Always append or refresh completed stage outputs in `packs/{{source_id}}/workflow_outputs.md`
- `post_generation`: write `packs/{{source_id}}/post.md`
- `image_sourcing`: write `packs/{{source_id}}/image_plan.md`
- `review_checklist`: write `packs/{{source_id}}/notes.md`
- `material_pack_spec`: finalize `packs/{{source_id}}/meta.md` and `packs/{{source_id}}/images/README.md`; refresh `post.md`, `image_plan.md`, `notes.md` if needed
- `platform_adaptation`: write `packs/{{source_id}}/platform_assets.md`
- Material pack is complete only when `post.md`, `meta.md`, `image_plan.md`, `notes.md`, `images/README.md` all exist

## Dependencies

- `image_sourcing` requires `draft_post`
- `review_checklist` requires `source_analysis`, `content_strategy`, `post_generation`, `image_sourcing`
- `material_pack_spec` requires `review_report.status = completed`
- `platform_adaptation` requires `material_pack`
- do not skip upstream dependencies

## Tracking

- files:
  - `tracking/content_pipeline.tsv`
  - `tracking/status_legend.md`
  - `05_output/update_tracking.md`
- update tracking after each completed main stage
- if local files and tracking conflict, prefer verifiable local file state + stage dependency rules, then repair tracking

## Agent Contract

When user provides only `SEXXX` or `执行 SEXXX`, agent must:

1. read this file
2. read files in Load Order
3. locate `slow-english/posts/{{source_id}}.md`
4. inspect tracking
5. start from `current_stage`; if missing, start from `source_analysis`
6. continue until `ready_to_publish`, unless user limits scope or flow becomes `blocked`
7. write outputs to project files, not only chat
8. use only current source file, current workflow files, current tracking, and current local outputs for the same `source_id` when resuming
9. do not use `git` history, deleted files, other source packs, or example packs as generation reference unless user explicitly asks to compare, restore, or review history

## Scope Variants

- `只到正文` / `只生成文案`: stop after `03_generate/post_generation.md`; write only `workflow_outputs.md` and `post.md`; update tracking as `post_generation` completed; do not create `meta.md`, `image_plan.md`, `notes.md`, `images/README.md`, `platform_assets.md`
- `不生成图片`: do not enter `03_generate/image_sourcing.md`; if `post_generation` is not completed, continue until `post_generation` completes and then stop; otherwise stop immediately; do not create image, review, material-pack, or platform files
- `重跑 {{source_id}}`: rerun from `source_analysis` using current source and current workflow files; rebuild files in scope; do not restore old content from history
- `清空 {{source_id}}`: delete generated pack files for this `source_id` and reset tracking to `source_analysis`
- If both `只到正文` and `不生成图片` are present, stop after `post_generation`

## Command Templates

- `按 au-cn-social-flow/README.md 执行 SE002`
- `按 au-cn-social-flow/README.md 执行 SE002，只到正文`
- `按 au-cn-social-flow/README.md 执行 SE002，不生成图片`
- `按 au-cn-social-flow/README.md 重跑 SE002`
- `按 au-cn-social-flow/README.md 清空 SE002`
