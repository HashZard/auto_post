# Output Format

任务：将审核通过的结果整理为统一输出包。

输入：
- `approved_draft`：`{{approved_draft}}`
- `image_plan`：`{{image_plan}}`
- `review_result`：`{{review_result}}`

请按固定顺序输出：
- `title`：内容标题
- `summary`：内容摘要
- `body`：正文
- `image_recommendation`：图片建议
- `usage_notes`：使用说明
- `review_status`：审核状态

格式要求：
- 字段名稳定
- 顺序固定
- 易于复制和复用
- 适合后续平台适配

完成判定：
- 输出结构统一
- 能作为最终交付结果直接使用
