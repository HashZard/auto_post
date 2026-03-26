# AI Content Flow

这是一个“基于文件结构的 AI 内容生成流程系统”。

设计原则：
- 用目录表示阶段
- 用文件表示模块
- 用 Prompt 控制 AI 行为
- 用稳定字段连接上下游
- 不绑定具体平台或业务

推荐执行顺序：
1. `00_core/system_role.md`
2. `00_core/global_rules.md`
3. `01_input/topics.md`
4. `01_input/parameters.md`
5. `02_plan/task_breakdown.md`
6. `03_generate/content_generation.md`
7. `03_generate/style_control.md`
8. `03_generate/image_strategy.md`
9. `04_review/review_rules.md`
10. `05_output/output_format.md`

推荐在模块之间传递的稳定字段：
- `topic_definition`
- `parameter_definition`
- `task_plan`
- `draft`
- `styled_draft`
- `image_plan`
- `review_result`
- `approved_draft`

模块回退规则：
- 如果审核不通过，优先根据 `route_back` 返回对应模块重新生成
- 内容问题返回 `03_generate/content_generation.md`
- 风格问题返回 `03_generate/style_control.md`
- 输入定义不清时返回 `01_input/`

扩展方式：
- 新增模块时保持“一文件一职责”
- 优先新增文件，不要让旧文件承担过多职责
- 新模块应沿用相同的输入、输出、约束、完成判定结构
