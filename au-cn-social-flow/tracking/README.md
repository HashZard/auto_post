# Tracking

这个目录用于管理中文社媒素材包的生产流程状态。

目标：
- 跟踪每个 `source_id` 的处理进度
- 明确每一篇内容目前卡在哪个环节
- 让“原文爬取、主题理解、正文生成、图片搜索、平台发布准备”等步骤可见
- 支持后续批量生产、人工接力和断点续做

推荐文件：
- `content_pipeline.tsv`：主状态表
- `status_legend.md`：状态与阶段说明
- 流程更新规则见 `../05_output/update_tracking.md`

## 主状态表设计

`content_pipeline.tsv` 使用 `TSV` 格式，便于人工查看、筛选和编辑。

建议字段：
- `source_id`：源内容 ID，例如 `SE001`
- `source_title`：源标题
- `source_fetch_status`：原文抓取状态
- `topic_analysis_status`：源文分析 + 内容策略状态
- `rewrite_status`：正文改写状态
- `image_status`：图片搜索 / 下载 / 授权记录状态
- `platform_status`：平台发布准备状态
- `publish_status`：发布状态
- `current_stage`：当前主阶段
- `material_pack_status`：素材包状态
- `material_pack_path`：素材包目录
- `scheduled_date`：建议发布日期
- `priority`：优先级
- `updated_at`：最近更新时间
- `notes`：备注

## 推荐主阶段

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

## 使用方式

每生成一篇新内容时，至少更新以下字段：
- `rewrite_status`
- `image_status`
- `material_pack_status`
- `current_stage`
- `updated_at`
- `notes`

如果已经生成了完整素材包：
- `material_pack_status = completed`
- `current_stage = ready_to_publish` 或 `platform_packaging`
- `material_pack_path` 填入对应 folder

如果图片已经搜完并整理好：
- `image_status = completed`

如果只是完成了文案但还没做平台适配：
- `platform_status = pending`

## 推荐工作顺序

1. 源 podcast 已抓取
2. 源文分析完成
3. 内容策略完成
4. 中文正文完成
5. 图片搜索与记录完成
6. 审核完成
7. 平台文案适配完成
8. 整理素材包
9. 排期发布
10. 发布后回写状态
