# Image Sourcing

任务：基于 `draft_post` 的主题、子主题和场景关键词，输出可直接归档到 `image_plan.md` 的图片方案，并记录候选图、选中图和授权状态。

前置条件：

- 本模块只能在 `03_generate/post_generation.md` 完成后执行
- 必须已经拿到 `draft_post`
- 如果 `draft_post` 缺失、为空，或仍是草稿占位内容，则停止本模块，不开始找图

输入：

- `source_id`：`{{source_id}}`
- `draft_post`：`{{draft_post}}`
- `post_generation`：`{{post_generation}}`
- `project_profile`：`{{project_profile}}`

输出：

- `image_sourcing`
  - `image_topics`
    - `topic_name`
    - `use_case`
    - `subtopics`
      - `subtopic_name`
      - `use_case`
  - `english_search_queries`
    - `topic_name`
    - `subtopic_name`
    - `query`
    - `query_intent`
  - `candidate_images`
    - `filename`
    - `topic_name`
    - `subtopic_name`
    - `use_case`
    - `source_page`
    - `direct_url`
    - `license`
    - `attribution_needed`
    - `local_save_path`
    - `selection_status`
  - `selected_images`
    - `filename`
    - `topic_name`
    - `subtopic_name`
    - `use_case`
    - `source_page`
    - `direct_url`
    - `license`
    - `attribution_needed`
    - `local_save_path`
    - `selection_status`
  - `license_notes`
  - `image_notes`

通过条件：

- 每个 `topic` 至少有 `2` 张 `candidate_images`
- 每个 `subtopic` 至少有 `2` 张 `candidate_images`；如果确实无法满足，必须在 `image_notes` 里说明
- `selected_images` 必须来自 `candidate_images`
- `selected_images` 的字段要和 `images/README.md` 一一对应
- 若尚未下载，`local_save_path` 写成 `pending_download`
- 若已下载，`local_save_path` 必须指向 `packs/{{source_id}}/images/` 下的文件

回退规则：

- 如果 `draft_post` 缺失或质量不足，回退到 `03_generate/post_generation.md`
- 如果授权信息不清，图片只能保留在 `candidate_images`，不得进入 `selected_images`

说明：

- `image_sourcing` 的字段名会原样归档到 `image_plan.md`，不要另起一套键名
- 所有搜图判断必须以后生成的 `draft_post` 为准，不要跳过正文直接找图
- 先从正文中提取“主题、子主题、场景、动作、专有名词、地点或制度名词”，再组织英文搜索词
- 搜索关键词优先使用英文，不必强制输出中文搜索词
- 优先使用真实照片，不用 AI 生成图
- 优先使用授权清晰的来源
- 主题图优先承担“总览 / 氛围 / 主叙事”作用
- 子主题图优先承担“细节 / 动作 / 场景 / 例子”作用
- 整组图片要尽量形成互补，而不是重复同一类画面
