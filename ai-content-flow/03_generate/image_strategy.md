# Image Strategy

任务：为内容提供图片策略，不生成图片本身。

输入：
- `styled_draft`：`{{styled_draft}}`

请输出以下字段：
- `visual_theme`：主视觉主题
- `image_descriptions`：3 条可用画面描述
- `search_queries`：3 组图片搜索关键词
- `avoid_elements`：应避免的视觉元素
- `placement_suggestions`：图片与正文的对应位置建议

限制：
- 不生成图片文件
- 不绑定具体图片平台
- 描述保持抽象、通用、可迁移

完成判定：
- 图片建议与正文一致
- 可直接给到设计、搜索或生成环节使用
