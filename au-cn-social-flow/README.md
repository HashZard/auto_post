# AU CN Social Flow

这是一个基于文件和固定字段驱动的中文澳洲文化社交媒体内容工作流。

## 用途

- 以 `slow-english/posts/` 中的英文 podcast 正文为输入
- 生成面向在澳华人的中文社交媒体内容
- 主题聚焦澳洲文化、生活方式、制度、习惯、地方特色与社会常识
- 每篇内容生成一个独立素材包
- 配图优先真实照片，并记录来源、授权和本地保存状态

## 核心原则

- 用目录表示阶段
- 用文件表示模块
- 用固定字段连接上下游
- 上游负责提炼，下游负责执行，不重复做同一层工作
- 每一步完成后都要同步更新 tracking
- 审核未通过时必须明确回退模块
- 素材包完成不等于平台适配完成

## 配置加载顺序

1. `00_core/system_role.md`
2. `00_core/global_rules.md`
3. `00_core/project_profile.md`

## 主流程顺序

1. `01_input/source_analysis.md`
2. `02_plan/content_strategy.md`
3. `03_generate/post_generation.md`
4. `03_generate/image_sourcing.md`
5. `04_review/review_checklist.md`
6. `05_output/material_pack_spec.md`
7. `06_platform/platform_adaptation.md`
8. `publish`

说明：

- `05_output/update_tracking.md` 是伴随动作，不是独立主阶段
- `current_stage` 统一表示下一步待处理的主阶段；终态时使用 `ready_to_publish`、`published` 或 `blocked`

## 统一传递字段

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

## 素材包结构

建议目录形态：

- `packs/SE001/`
- `packs/SE002/`
- 每个目录对应一个 `source_id`

完整素材包至少包含：

- `post.md`：中文正文
- `meta.md`：标题、摘要、标签、短版种子和发布建议
- `image_plan.md`：正文主题对应的搜图方案、英文关键词、候选图和最终选图
- `notes.md`：审核摘要、人工跟进项和发布风险
- `images/README.md`：图片来源、授权、下载状态和用途说明

补充说明：

- `images/` 目录用于存放已下载图片；如果尚未下载，也要在 `images/README.md` 中明确写出 `pending_download`
- `platform_assets.md` 是平台适配阶段的归档产物，位置为 `packs/{{source_id}}/platform_assets.md`
- `platform_assets.md` 不是 `material_pack` 完成的前置门槛

## 阶段依赖与回退

- `03_generate/post_generation.md` 必须先于 `03_generate/image_sourcing.md`
- `03_generate/image_sourcing.md` 必须依赖 `draft_post`，不得跳过正文直接找图
- `04_review/review_checklist.md` 输出统一为 `review_report`
- 只有 `review_report.status = completed` 时，才允许进入 `05_output/material_pack_spec.md`
- 如果 `review_report.status = needs_review`，必须填写 `rework_target` 并回退到对应模块
- 如果 `review_report.status = blocked`，`current_stage` 应写为 `blocked`
- `material_pack` 完成后进入 `platform_adaptation`
- 只有 `platform_status = completed` 时，才允许进入 `ready_to_publish`

## 模块职责

- `01_input/source_analysis.md`：输出 `source_analysis`，核心是 `content_breakdown`
- `02_plan/content_strategy.md`：输出 `content_strategy`，核心是 `核心内容拆解` 段的 `section_blueprint` 和 `subtopic_usage_plan`
- `03_generate/post_generation.md`：输出 `post_generation`，核心是 `recommended_title`、`summary`、`draft_post` 和 `short_version_seed`
- `03_generate/image_sourcing.md`：输出 `image_sourcing`，核心是 `image_topics`、`candidate_images`、`selected_images` 和 `license_notes`
- `04_review/review_checklist.md`：输出 `review_report`，决定通过、回退或阻断
- `05_output/material_pack_spec.md`：将通过审核的结果整理成固定素材包，并输出 `material_pack`
- `06_platform/platform_adaptation.md`：基于 `material_pack` 生成分平台产物，并归档为 `platform_assets`

## Tracking

建议同时维护：

- `tracking/content_pipeline.tsv`：整套内容生产进度表
- `tracking/status_legend.md`：状态定义说明
- `05_output/update_tracking.md`：状态回写规则
