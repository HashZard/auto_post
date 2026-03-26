# Source Analysis

任务：一次性完成源文识别、主题提炼、客观化改写准备。

输入：
- `source_post_path`：`{{source_post_path}}`
- `source_post_content`：`{{source_post_content}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `source_id`：如 `SE001`
- `source_title`：源标题
- `source_summary`：源文简述
- `main_theme`：主主题
- `subthemes`：子主题
- `must_keep_points`：必须保留的信息点
- `must_drop_points`：不应直接沿用的内容
- `first_person_elements`：原文中的第一人称表达
- `geo_bias_elements`：原文中的城市、州、地区偏置线索
- `objective_brief`：客观化后的内容说明框架
- `recommended_scope`：建议写成全国语境 / 地区语境 / 城市语境
- `source_risk_flags`：需要特别注意的问题

限制：
- 不开始写中文成稿
- 不开始设计图片
- 不输出散文式说明，必须按字段回答
