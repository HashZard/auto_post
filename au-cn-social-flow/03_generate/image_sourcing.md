# Image Sourcing

任务：完成配图方案、候选图搜索、图片下载与授权记录。

输入：
- `source_id`：`{{source_id}}`
- `recommended_title`：`{{recommended_title}}`
- `draft_post`：`{{draft_post}}`
- `content_strategy`：`{{content_strategy}}`
- `project_profile`：`{{project_profile}}`

请输出以下字段：
- `visual_direction`：主视觉方向
- `image_slots`：需要几张图以及各自用途
- `search_keywords_zh`：中文搜索关键词
- `search_keywords_en`：英文搜索关键词
- `source_priority`：优先搜索的平台顺序
- `candidate_images`：3 到 8 张候选图，必须包含：
  - `filename`
  - `use_case`
  - `source_page`
  - `direct_url`
  - `license`
  - `attribution_needed`
  - `local_save_path`
  - `selection_status`
- `selected_images`：最终建议使用的图片
- `license_notes`：授权提醒
- `image_notes`：图片使用说明

执行要求：
- 优先使用真实照片
- 优先使用授权清晰的来源
- 若图片已下载，必须写明本地路径
- 若图片未下载，必须明确写成“候选未下载”
- 不要只停留在抽象配图思路
