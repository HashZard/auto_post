# Topics Definition

任务：把原始 `topics` 整理为可执行的主题定义。

输入：
`{{topics}}`

请输出以下字段：
- `core_topic`：核心主题
- `subtopics`：子主题列表
- `intent`：本次内容要解决的核心问题
- `must_cover`：必须覆盖的点
- `must_avoid`：不应涉及的点
- `info_gaps`：当前信息缺口

限制：
- 不开始写正文
- 不做风格润色
- 不添加未被要求的业务设定

完成判定：
- 主题边界清晰
- 可以直接交给后续模块继续处理
