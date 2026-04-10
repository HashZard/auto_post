# Source Analysis

任务：一次性完成源文识别、内容过滤与结构提炼，输出供下游写中文正文使用的关键信息包。

输出定位：
- 这一步的输出不是正文，也不是内容策略
- 这一步的输出应是“原文经过过滤后的关键信息包”
- 结果要能直接服务下一步根据原文结构与主题撰写中文正文
- 结果中应同时保留可关联、可补充、可扩展的内容线索

输入：
- `source_post_path`：`{{source_post_path}}`
- `source_post_content`：`{{source_post_content}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `source_id`：如 `SE001`
- `source_title`：源标题
- `content_breakdown`：结构化正文提炼，格式固定为：
  - `theme`
    - `summary`
  - `subtopics`
    - 每个 `subtopic` 必须包含：
      - `title`
      - `keywords`
      - `summary`
      - `expansion_points`

- `geo_scope_notes`：原文中的地理偏置线索，以及下游应写成全国语境 / 地区语境 / 城市语境的建议；该字段用于内部判断，不要求把纠偏说明原样写进成稿
- `source_risk_flags`：需要特别注意的问题

`content_breakdown` 输出示例：

```yaml
content_breakdown:
  theme:
    summary: 这篇原文主要在解释……
  subtopics:
    - title: 子主题-1
      keywords:
        - keyword-1
        - keyword-2
      summary: 这一部分主要讲……
      expansion_points:
        - 可补充的背景信息 1
        - 可关联的制度或文化点 2
    - title: 子主题-2
      keywords:
        - keyword-3
        - keyword-4
      summary: 这一部分主要讲……
      expansion_points:
        - 可补充的背景信息 1
        - 可关联的制度或文化点 2
```

限制：
- 不开始写中文成稿
- 不开始制定完整内容策略
- 不开始设计图片
- 不输出散文式说明，必须按字段回答
- 不要把原文照搬成摘要，应先过滤、再提炼、再结构化输出

识别原则：
- 如果源 podcast 为了讲主题而穿插作者个人经历，应优先识别为可删除内容
- 只有当个人经历本身对理解主题不可缺少时，才保留为“客观案例”
- `content_breakdown` 的目标是给下游提供“可直接据此写正文”的结构化提炼结果
- 如果原文里的城市信息可以直接被吸收为更上位的澳洲整体语境，应在本步骤优先标记为“可吸收”，不要把“这只是局部案例”变成下游正文必须直说的话
- `theme.summary` 用一句到几句话概括原文核心主题
- 每个 `subtopic` 应对应原文中的一个主要信息块或逻辑层次
- `keywords` 优先提取下游写作时可能重复使用的核心概念、专有名词、制度名词、地点名词或动作词
- `summary` 只保留下游写正文真正需要的信息，不要重复堆砌原文细节
- `expansion_points` 只能写与当前子主题直接相关的扩展线索，不能离题发挥
