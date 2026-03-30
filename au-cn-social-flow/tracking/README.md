# Tracking

这个目录用于管理中文社媒素材包的生产流程状态。

目标：

- 跟踪每个 `source_id` 的处理进度
- 明确每一篇内容下一步该处理哪个阶段
- 让源文分析、内容策略、正文、图片、审核、成包、平台适配和发布状态可见
- 支持批量生产、人工接力和断点续做

推荐文件：

- `content_pipeline.tsv`：主状态表
- `status_legend.md`：状态与阶段说明
- `../05_output/update_tracking.md`：流程更新规则

## 主状态表设计

`content_pipeline.tsv` 使用 `TSV` 格式，便于人工查看、筛选和编辑。

建议字段：

- `source_id`
- `source_title`
- `source_fetch_status`
- `source_analysis_status`
- `strategy_status`
- `rewrite_status`
- `image_status`
- `review_status`
- `material_pack_status`
- `platform_status`
- `publish_status`
- `current_stage`
- `stage_result`
- `material_pack_path`
- `scheduled_date`
- `priority`
- `updated_at`
- `notes`

## current_stage 约定

`current_stage` 统一表示下一步待处理的主阶段；终态时使用 `ready_to_publish`、`published` 或 `blocked`。

允许值：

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

## 推荐工作顺序

1. 源内容抓取完成
2. `source_analysis` 完成
3. `content_strategy` 完成
4. `post_generation` 完成
5. `image_sourcing` 完成
6. `review_checklist` 完成
7. `material_pack_spec` 完成
8. `platform_adaptation` 完成
9. 排期与发布
10. 发布后回写状态

## 使用方式

每个阶段完成后，至少更新以下字段：

- `current_stage`
- `stage_result`
- `updated_at`
- `notes`

进入下游前，建议同步确认以下状态字段：

- `source_analysis_status`
- `strategy_status`
- `rewrite_status`
- `image_status`
- `review_status`
- `material_pack_status`
- `platform_status`
- `publish_status`

如果已经生成固定素材包：

- `material_pack_status = completed`
- `material_pack_path` 填入对应目录
- `current_stage` 应推进到 `platform_adaptation`，而不是直接写 `ready_to_publish`

如果平台适配已经完成：

- `platform_status = completed`
- `current_stage = ready_to_publish`

## 迁移说明

旧字段 `topic_analysis_status` 已拆分为：

- `source_analysis_status`
- `strategy_status`

旧阶段值 `strategy_planning`、`review`、`platform_packaging` 已废弃，请统一替换为：

- `content_strategy`
- `review_checklist`
- `material_pack_spec`

控制原则：

- `image_sourcing` 不应直接依赖 `source_analysis` 开始执行，必须依赖 `post_generation` 产物
- 只有当 `rewrite_status = completed` 时，才允许进入图片阶段
- `content_strategy` 应消费 `source_analysis.content_breakdown`，而不是重复做原文提炼
- `post_generation` 应消费 `section_blueprint` 与 `subtopic_usage_plan`，而不是脱离蓝图自由生成；其中 `section_blueprint` 只约束 `核心内容拆解` 段
- `platform_adaptation` 完成前，不要把 `current_stage` 写成 `ready_to_publish`
