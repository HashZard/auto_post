# Review Checklist

任务：按固定检查项审核内容是否可进入素材包整理阶段，并输出唯一审核对象 `review_report`。

前置条件：

- `source_analysis`、`content_strategy`、`post_generation`、`image_sourcing` 已完成
- 输入字段完整且可追溯

输入：

- `source_analysis`：`{{source_analysis}}`
- `content_strategy`：`{{content_strategy}}`
- `post_generation`：`{{post_generation}}`
- `image_sourcing`：`{{image_sourcing}}`
- `project_profile`：`{{project_profile}}`

输出：

- `review_report`
	- `status`：`completed` / `needs_review` / `blocked`
	- `content_check`：`passed` / `needs_rework` / `blocked`
	- `geo_scope_check`：`passed` / `needs_rework` / `blocked`
	- `audience_fit_check`：`passed` / `needs_rework` / `blocked`
	- `image_check`：`passed` / `needs_rework` / `blocked`
	- `platform_check`：`passed` / `needs_rework` / `blocked`
	- `issues`
	- `revision_advice`
	- `rework_target`
	- `reviewer_notes`

通过条件：

- `status = completed`
- 内容忠于源主题
- 已完成源作者口吻到项目品牌栏目口吻的转换
- 未把局部城市经验误写成全国常态
- 已按固定六段逻辑完成成稿，且最终正文不显示二级标题
- 正文未残留源播客或来源说明痕迹
- 如保留城市案例，表达已自然融入正文，而不是写成单独的地域免责声明
- 图片方案与正文匹配
- 已具备进入 `material_pack_spec` 的条件

回退规则：

- `status = needs_review` 时，必须填写 `rework_target`
- `rework_target` 只能是 `source_analysis`、`content_strategy`、`post_generation`、`image_sourcing`
- `status = blocked` 时，必须在 `reviewer_notes` 中说明阻断原因，例如输入缺失、事实风险、授权问题

重点检查：

- 是否忠于源主题
- 是否完成源作者口吻到项目品牌栏目口吻的转换
- 是否把局部城市经验误写成全国常态
- 是否按固定六段逻辑组织全文且未显示分节标题
- 是否仍带有 `Slow English`、podcast 或“本期节目”这类来源痕迹
- 是否存在为纠正地域范围而单独补出的突兀说明段
- 是否适合在澳华人阅读
- 是否已经具备成包条件
- 是否方便后续平台适配

说明：

- 只有 `review_report.status = completed` 时，才允许进入 `05_output/material_pack_spec.md`
- 如果 `review_report.status = needs_review`，应回退到 `rework_target` 对应模块修改后再复审
