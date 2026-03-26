# Slow English

这个目录用于存放 `slowenglish.info` 相关的抓取输入和输出文件。

当前结构：
- `input/titles.txt`：标题列表输入文件
- `input/post_index.tsv`：URL 和标题对应表
- `tracking/content_status.tsv`：内容记录表 / 状态表
- `posts/`：每篇正文的独立输出文件

约定：
- `input/titles.txt` 保存纯标题列表
- `input/post_index.tsv` 保存 `URL<TAB>标题`
- 后续抓取优先使用 `post_index.tsv`，避免标题反推 URL 时出错
- `tracking/content_status.tsv` 使用 `TSV` 格式，便于人工编辑和后续扩展
- 每篇文章保存为一个独立文件，放入 `posts/`

状态表字段：
- `id`：内部稳定 ID，例如 `SE001`
- `status`：主状态，当前默认值为 `pending`
- `stage`：所处阶段，当前默认值为 `discovered`
- `title`：文章标题
- `source_url`：源页面 URL
- `output_file`：预期输出文件路径
- `last_attempt_at`：最近一次处理时间
- `updated_at`：最近一次状态更新时间
- `notes`：备注

建议把 `status` 保持为可扩展字段，例如：
- `pending`
- `fetching`
- `fetched`
- `cleaned`
- `reviewed`
- `failed`
- `skipped`

建议标题格式示例：
- `Podcast 163 – Australia’s Tim Tam Biscuits`
- `Podcast 154 – My Local Shopping Centre`
