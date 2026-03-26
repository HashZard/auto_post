# Project Profile

这是项目级常量，不是单篇内容级变量。

项目目标：
- 基于 `slow-english/posts/` 中的英文 podcast 正文
- 生成面向在澳华人的中文社交媒体内容
- 主题聚焦澳洲文化、生活方式、制度、习惯、地方特色与社会常识
- 发布节奏为隔天一篇

固定受众：
- 在澳新移民
- 在澳留学生
- 陪读家长
- 希望更系统理解澳洲生活的长期居住华人

固定内容目标：
- 帮助读者理解澳洲日常生活和文化逻辑
- 不做英语学习材料
- 不做 podcast 摘要
- 不做第一人称随笔

默认写作视角：
- 客观介绍视角
- 在澳生活观察视角
- 华人读者可理解、可共鸣的解释视角

默认结构模板：
1. 标题
2. 开头导语
3. 主题背景
4. 核心内容拆解
5. 对在澳华人的关联说明
6. 结尾总结

默认地理范围规则：
- 优先写成“澳洲整体语境”
- 城市或州只作为案例，不默认代表全国
- 只有城市特有主题才使用强地域限定

默认图片策略：
- 优先真实照片，不用 AI 生成图
- 优先来源清晰、授权明确的图片
- 候选来源优先级：Wikimedia Commons > Unsplash / Pexels > 其他可复用图库

固定素材包结构：
- `packs/{{source_id}}/post.md`
- `packs/{{source_id}}/meta.md`
- `packs/{{source_id}}/image_plan.md`
- `packs/{{source_id}}/notes.md`
- `packs/{{source_id}}/images/`
- `packs/{{source_id}}/images/README.md`

固定 tracking 文件：
- `tracking/content_pipeline.tsv`
- `tracking/status_legend.md`
