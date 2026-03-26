# AU CN Social Flow

这是一个“基于文件结构的中文澳洲文化社交媒体内容生成系统 v2”。

用途：
- 以 `slow-english/posts/` 中的英文 podcast 正文为输入
- 生成面向在澳华人的中文社交媒体内容
- 主题聚焦澳洲文化、生活方式、制度、习惯、地方特色与社会常识
- 每篇内容生成一个独立素材包
- 配图使用真实照片，并尽可能落地到候选图下载与授权记录

设计原则：
- 用目录表示阶段
- 用文件表示模块
- 用 Prompt 控制 AI 行为
- 用固定字段连接上下游
- 用固定素材包结构约束最终产物
- 用 tracking 表管理生产流程

推荐执行顺序：
1. `00_core/system_role.md`
2. `00_core/global_rules.md`
3. `00_core/project_profile.md`
4. `01_input/source_analysis.md`
5. `02_plan/content_strategy.md`
6. `03_generate/post_generation.md`
7. `03_generate/image_sourcing.md`
8. `04_review/review_checklist.md`
9. `05_output/material_pack_spec.md`
10. `05_output/update_tracking.md`
11. `06_platform/platform_adaptation.md`

推荐传递字段：
- `source_analysis`
- `content_strategy`
- `post_generation`
- `image_sourcing`
- `review_result`
- `material_pack`
- `tracking_update`
- `platform_assets`

建议素材包目录形态：
- `packs/SE001/`
- `packs/SE002/`
- 每个目录对应一个 post

建议同时维护：
- `tracking/content_pipeline.tsv`：整套内容生产进度表
- `tracking/status_legend.md`：状态定义说明

每个素材包必须包含：
- `post.md`：中文正文
- `meta.md`：标题、摘要、标签、发布日期建议
- `image_plan.md`：配图说明、关键词、候选来源方向
- `notes.md`：人工修改建议、风险提示、补充点
- `images/`：图片文件目录
- `images/README.md`：图片来源、授权、用途说明

建议追踪的生产环节：
- 原文爬取
- 源文分析
- 内容策略
- 正文生成
- 图片搜索与下载
- 审核
- 平台发布适配
- 排期与发布状态

v2 变化：
- 合并了重复的理解步骤，减少来回传递
- 合并了标题与正文生成，避免标题和正文脱节
- 将图片步骤从“只做方案”升级为“方案 + 搜索 + 下载 + 授权记录”
- 将 tracking 更新写成正式模块
- 将平台适配写成正式模块
