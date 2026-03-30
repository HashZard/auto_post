# SE002 Workflow Outputs

- executed_at: `2026-03-30T13:29:58Z`
- source_post_path: `slow-english/posts/SE002.md`
- execution_note: `tracking/content_pipeline.tsv` 中的 `SE002` 已有阶段状态，但本地 `packs/SE002/` 目录缺失；本次按源文重新执行全流程并重建素材包。

## 01_input/source_analysis.md

### 输入

- `source_post_path`: `slow-english/posts/SE002.md`
- `project_profile`: `au-cn-social-flow/00_core/project_profile.md`

### 处理结果

```yaml
source_analysis:
  source_id: SE002
  source_title: Podcast 2 – Australian Rules Football
  content_breakdown:
    theme:
      summary: 原文借作者在墨尔本看球的经验，介绍澳式足球的基本玩法、比赛特点和看球氛围，核心不是规则大全，而是说明它为什么会成为澳洲尤其墨尔本的重要体育文化场景。
    subtopics:
      - title: 墨尔本体育语境下的 footy 存在感
        keywords:
          - Melbourne
          - footy
          - Grand Final
          - MCG
          - sports fans
        summary: 原文先把澳式足球放进墨尔本浓厚的体育氛围里，用总决赛观众规模和 MCG 这样的球场地标说明它在城市公共生活中的高能见度。
        expansion_points:
          - 下游可补充“墨尔本是强案例，不自动代表全澳所有地区热度一致”
          - 可把 MCG 写成理解澳洲大型体育场景的代表性空间
      - title: 澳式足球的基本玩法与比赛观感
        keywords:
          - Australian Rules Football
          - oval ball
          - 18 players
          - long kicking
          - handball
          - mark
        summary: 原文用最少信息解释了比赛怎么打，重点放在椭圆球、18 人、速度快、身体对抗强和高空接球等容易帮助观众建立印象的特征。
        expansion_points:
          - 下游可把 sport name 和 league name 区分清楚，避免把 AFL 直接写成运动本体
          - 可用平实语言解释 handball 和 mark，帮助从未看过的人建立观赛抓手
      - title: 俱乐部身份与球迷文化
        keywords:
          - AFL
          - footy fans
          - Collingwood
          - Essendon
          - rivalry
          - membership
        summary: 原文强调球迷对球队的长期站队和对 rival 的情绪，说明 footy 的吸引力不仅来自比赛本身，也来自俱乐部认同和球迷文化。
        expansion_points:
          - 下游可把围巾、冷帽、队服、赛前到场等写成日常文化符号
          - 可弱化具体球队会员数字，保留“球迷认同很强”的结论
      - title: 现场看球的情绪与仪式感
        keywords:
          - matchday
          - crowd
          - umpire
          - Michael Long
          - Great Southern Stand
          - cheering
        summary: 原文最有感染力的部分来自现场经验，包括球迷对裁判的反应、整片看台一起起身欢呼，以及明星球员带动全场情绪的时刻。
        expansion_points:
          - 下游可把这部分写成“为什么很多人坚持去现场”的解释
          - Michael Long 可作为局部案例保留，但不应让个人回忆占掉正文主线
  geo_scope_notes:
    - 原文明显带有墨尔本偏置，MCG、Grand Final、Essendon 和作者支持倾向都来自个人城市经验。
    - 下游应写成“澳洲知名体育文化现象”，把墨尔本处理为最典型案例，而不是默认全国所有地区的投入程度完全相同。
    - 凡是出现 MCG、Essendon、Collingwood 等内容，都应明确其案例属性，避免写成全国共通事实。
  source_risk_flags:
    - 原文含有 2012 年具体会员数等时间性细节，不宜直接照搬。
    - 作者个人支持 Essendon，存在明显主观立场，需要在中文稿中降噪。
    - “最古老足球队”等强判断容易引发事实争议，非正文必要信息。
  discardable_elements:
    - 作者列举自己在墨尔本看过很多运动项目的长串个人经历
    - 具体球队会员数字和“everyone loves to hate”式口语化判断
    - Michael Long 个人回忆中的细碎动作描写
```

### 待确认项

- 无

### 下一步可用字段

- `source_analysis`

## 02_plan/content_strategy.md

### 输入

- `source_analysis`
- `project_profile`

### 处理结果

```yaml
content_strategy:
  content_positioning:
    reader_angle: 从“看球不只是看比赛，而是看懂澳洲一种公共生活场景”切入，帮助在澳华人快速理解 footy 为什么频繁出现在日常语境中。
    content_value: 帮助读者用最低理解成本建立对澳式足球的文化认识，知道它为什么重要、现场为什么有情绪、以及墨尔本案例该如何看。
    reader_relevance: 在澳华人很容易在同事聊天、社区活动、学校和周末安排中碰到 footy；理解这项运动能直接提升对本地社交和生活节奏的感知。
  writing_focus:
    emphasis_points:
      - 强调 footy 是体育项目和城市公共生活场景的叠加体
      - 优先解释比赛观感和球迷文化，而不是堆砌规则
      - 把现场看球体验写成理解澳洲体育文化的入口
      - 明确墨尔本是典型案例，不代表所有地区热度完全一致
    downplay_points:
      - 作者支持 Essendon 的个人情绪
      - 具体球队会员数字和俱乐部历史排名式信息
      - Michael Long 回忆中的过细动作描写
    must_deliver_messages:
      - 澳式足球的重要性不只在比赛本身，也在于它如何进入澳洲人的周末和社交
      - 读者不需要先背完整规则，也能先理解这项运动的文化意义
      - 墨尔本是理解 footy 的高强度样本，但中文稿不能把局部经验写成全国常态
  background_additions:
    - 首次出现时区分澳式足球（Australian Rules Football）与澳大利亚足球联赛（Australian Football League, AFL）
    - 解释 footy 是日常口语称呼，不必写成纯体育术语帖
    - 用简明语言补充 handball、mark、身体对抗和速度感为何决定观赛体验
  geo_scope_plan:
    - 全文以澳洲整体语境表述主题价值
    - MCG 和墨尔本只作为最典型案例，用来承接原文信息密度
    - 避免使用“澳洲人都”“全澳每个城市都”这类绝对化表达
  section_blueprint:
    section_name: 核心内容拆解
    purpose: 让读者先建立对比赛的最小理解，再看见它如何延伸为球迷文化和现场情绪，从而把体育现象读成生活文化。
    source_basis:
      - 墨尔本体育语境下的 footy 存在感
      - 澳式足球的基本玩法与比赛观感
      - 俱乐部身份与球迷文化
      - 现场看球的情绪与仪式感
    writing_notes:
      - 第一层先解释这项运动的关键观赛抓手，避免堆规则术语
      - 第二层转到俱乐部认同、球迷着装、对裁判反应等文化细节
      - 第三层用 MCG 现场氛围解释为什么很多人坚持去现场，同时明确墨尔本是案例
  subtopic_usage_plan:
    - subtopic_title: 墨尔本体育语境下的 footy 存在感
      usage_role: 作为主题背景与核心段落的开门信息，先告诉读者这不是冷门小众运动
      recommended_section: 主题背景
      expansion_use: 用 MCG 和大场面引出“footy 是公共生活的一部分”，但同时提醒它是强案例
    - subtopic_title: 澳式足球的基本玩法与比赛观感
      usage_role: 作为核心内容拆解的第一层，让读者先抓住这项运动怎么看
      recommended_section: 核心内容拆解
      expansion_use: 用最少术语解释椭圆球、18 人、长踢、handball 和 mark，让下游读者不被规则挡住
    - subtopic_title: 俱乐部身份与球迷文化
      usage_role: 作为核心内容拆解的第二层，解释为什么球迷会长期投入
      recommended_section: 核心内容拆解
      expansion_use: 把围巾、队服、rivalry 和球迷认同写成日常文化线索，而不是球队档案
    - subtopic_title: 现场看球的情绪与仪式感
      usage_role: 作为核心内容拆解的收束层，解释现场魅力和集体声浪
      recommended_section: 核心内容拆解
      expansion_use: 用整片看台一起欢呼的场景解释 why go in person，并在结尾过渡到在澳华人的语境理解
```

### 待确认项

- 无

### 下一步可用字段

- `content_strategy`

## 03_generate/post_generation.md

### 输入

- `source_analysis`
- `content_strategy`
- `project_profile`

### 处理结果

```yaml
post_generation:
  title_options:
    - 为什么很多澳洲人一到球季就离不开 Footy
    - 看懂澳洲的球场文化，先从 footy 开始
    - 为什么澳式足球不只是比赛，也是澳洲生活的一部分
    - 从一场 footy 比赛，看懂澳洲人的周末情绪
  recommended_title: 为什么很多澳洲人一到球季就离不开 Footy
  opening_hook: 如果刚到澳洲，身边人忽然开始聊起某支球队、周末去不去球场，或者办公室里有人穿着队色围巾，很可能说的就是 footy。
  summary: 这篇内容把 Slow English 第二期里带有强烈墨尔本色彩的看球经验，整理成一篇面向在澳华人的中文文化帖，重点解释澳式足球为什么不只是比赛，而是会进入澳洲人的周末节奏、球迷身份认同和城市公共生活。
  draft_post: |
    # 为什么很多澳洲人一到球季就离不开 Footy

    如果刚到澳洲，身边人忽然开始聊起某支球队、周末去不去球场，或者办公室里有人穿着队色围巾，很可能说的就是 footy。它不只是比赛项目，更像一种会进入城市节奏、社交话题和周末安排的公共生活场景。

    ## 主题背景

    Slow English 第二期讲的是澳式足球（Australian Rules Football）。这篇源文一开始带着明显的墨尔本视角：大球场、总决赛、老牌俱乐部和作者支持的球队都来自当地经验。但把这些信息抽出来看，核心其实很清楚：澳式足球为什么能在澳洲拥有这么强的存在感，普通观众去现场时又会看到什么。

    对中文读者来说，这个主题的难点不在于背完整规则，而在于先建立一个基本判断：这项运动和足球、橄榄球都不一样，它在澳洲社会里承担的是“比赛 + 城市情绪 + 球迷身份认同”的复合角色。

    ## 核心内容拆解

    先看这项运动本身。澳式足球（Australian Rules Football）的比赛节奏很快，使用椭圆形球，两队各有 18 名球员，场上强调长距离踢球、快速转移、身体对抗和高空接球。源文特别提到 long kicking、handball 和 mark，这些词之所以重要，是因为它们直接决定了比赛观感：球移动得快，攻防切换频繁，观众很容易被节奏带进去。

    再看它为什么容易形成强烈的球迷文化。源文没有把重点放在复杂规则，而是反复写到球迷、俱乐部、对立关系和现场情绪。这说明 footy 在澳洲，尤其是墨尔本这样的城市里，不只是“看一场球”，更像是跟着某支队伍长期站队。围巾、冷帽、队服、赛前到场、对裁判判罚大声表达意见，这些都不是边角细节，而是这项运动如何进入日常生活的方式。

    最后看现场体验。作者写到 MCG（Melbourne Cricket Ground，墨尔本板球场）里整片看台一起起身、一起欢呼的瞬间，这类描述最能说明为什么很多人会坚持去现场。很多运动看直播也能明白输赢，但 footy 的现场魅力在于速度、碰撞、看台声浪和集体情绪是绑定的。也因此，墨尔本可以作为理解这项运动的典型案例，但写成中文内容时仍要记得，它是最强样本之一，不应被直接写成“全澳每个地方都一样”。

    ## 对在澳华人的关联说明

    对在澳华人来说，理解 footy 的价值，往往并不在于立刻变成资深球迷，而在于读懂本地语境。很多人会在同事闲聊、学校社区活动、酒吧看球、周末家庭安排里不断遇到这项运动。知道大家为什么会为一场比赛投入情绪，也更容易理解本地人的社交连接方式。

    另外，这也是一个很典型的“文化入口”主题。很多澳洲日常不是靠政策说明书理解的，而是靠这些公共场景慢慢看懂。看球时人们怎么表达支持、怎么调侃 rival team、怎么把周末安排和球季绑定在一起，其实都能反映澳洲社会对社区、归属感和公开情绪表达的接受度。

    ## 结尾总结

    如果把 footy 只理解成一种比赛，看到的只是规则；如果把它放回澳洲生活里看，看到的就是一整套体育文化。Slow English 这期最有价值的地方，不是教人记住多少术语，而是提醒读者：想看懂澳洲，很多时候要从球场、看台和周末安排这些真实场景开始。
  short_version_seed: 在澳洲生活一段时间，很难绕开 footy。它不只是比赛，而是会进入城市节奏、周末安排和社交话题的一种公共生活。想看懂澳式足球，不一定要先背完整规则，先看球场上的速度、看台上的声浪和俱乐部认同，往往就能更快理解澳洲体育文化为什么这么有存在感。
  key_takeaways:
    - 读懂 footy，不只是记规则，而是理解它为何会进入澳洲人的周末和社交
    - 比赛观感的关键词是速度、长踢、身体对抗和高空接球
    - 墨尔本是理解这项运动的高强度样本，但不应被写成全澳唯一标准
  tag_suggestions:
    - AFL
    - 澳式足球
    - 澳洲体育文化
    - 在澳华人
    - 墨尔本生活
  editor_notes:
    - 已主动删除源文中 2012 年具体会员数和过强的球队立场，避免时间性与主观性风险。
    - 正文控制在建议区间内，结构完整，无需因超长额外说明。
    - 所有城市元素都被处理为案例语境，没有覆盖全国语境。
```

### 待确认项

- 无

### 下一步可用字段

- `post_generation`
- `draft_post`

## 03_generate/image_sourcing.md

### 输入

- `source_id`: `SE002`
- `draft_post`
- `post_generation`
- `project_profile`

### 处理结果

```yaml
image_sourcing:
  image_topics:
    - topic_name: 澳式足球的球场氛围与观看场景
      use_case: 主图与组图总览，建立“这不只是比赛，也是澳洲公共生活场景”的整体感
      subtopics:
        - subtopic_name: 场上动作与规则感
          use_case: 配合正文解释长踢、争顶、身体对抗和比赛节奏
        - subtopic_name: 看台氛围与球迷文化
          use_case: 呈现观众声浪、俱乐部认同和集体参与感
  english_search_queries:
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: none
      query: AFL MCG wide shot crowd
      query_intent: 主图首轮搜索，优先找能同时看到球场和看台的总览图
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: none
      query: Australian rules football stadium wide photo
      query_intent: 主图备选，优先真实比赛照片
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      query: Australian rules football mark action photo
      query_intent: 找到能体现高空接球和争顶动作的画面
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      query: AFL tackle action Wikimedia Commons
      query_intent: 找到身体对抗和近距离动作细节
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 看台氛围与球迷文化
      query: AFL crowd fans stadium photo
      query_intent: 找到看台观众和满场氛围
    - topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 看台氛围与球迷文化
      query: Australian rules football supporters Wikimedia Commons
      query_intent: 找到球迷文化相关候选图
  candidate_images:
    - filename: afl-mcg-main.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: none
      use_case: 主图首选，适合做总览封面
      source_page: https://commons.wikimedia.org/wiki/File:AFL_MCG.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/4/43/AFL_MCG.jpg
      license: CC BY 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/afl-mcg-main.jpg
      selection_status: selected
    - filename: aussie-rules-at-the-mcg.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: none
      use_case: 主图备选，偏重比赛进行中的球场全景
      source_page: https://commons.wikimedia.org/wiki/File:Aussie_Rules_at_the_MCG.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/9/95/Aussie_Rules_at_the_MCG.jpg
      license: CC BY 2.0
      attribution_needed: yes
      local_save_path: pending_download
      selection_status: candidate
    - filename: pack-of-australian-rules-footballers.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      use_case: 动作图首选，表现争顶和身体对抗
      source_page: https://commons.wikimedia.org/wiki/File:Pack_of_Australian_rules_footballers.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/3/35/Pack_of_Australian_rules_footballers.jpg
      license: CC BY-SA 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/pack-of-australian-rules-footballers.jpg
      selection_status: selected
    - filename: aussie-rules-wikipedia.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      use_case: 规则细节备选，突出 mark 动作
      source_page: https://commons.wikimedia.org/wiki/File:Aussie_rules_wikipedia.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/c/c0/Aussie_rules_wikipedia.jpg
      license: Public domain
      attribution_needed: no
      local_save_path: pending_download
      selection_status: candidate
    - filename: afl-tackle.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      use_case: 身体对抗备选，适合突出比赛强度
      source_page: https://commons.wikimedia.org/wiki/File:Afl_tackle.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/6/67/Afl_tackle.jpg
      license: Public domain
      attribution_needed: no
      local_save_path: pending_download
      selection_status: candidate
    - filename: attendance-afl-crowd.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 看台氛围与球迷文化
      use_case: 看台氛围首选，适合说明现场规模和观众参与感
      source_page: https://commons.wikimedia.org/wiki/File:Attendance_afl.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/1/1e/Attendance_afl.jpg
      license: CC BY 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/attendance-afl-crowd.jpg
      selection_status: selected
    - filename: crowd-watching-afl-brisbane-1947.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 看台氛围与球迷文化
      use_case: 历史氛围备选，适合补充观众文化的延续性
      source_page: https://commons.wikimedia.org/wiki/File:Crowd_watching_AFL_game_in_Brisbane,_1947_(27443050650).jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/4/4d/Crowd_watching_AFL_game_in_Brisbane%2C_1947_%2827443050650%29.jpg
      license: Flickr Commons - No known copyright restrictions
      attribution_needed: yes
      local_save_path: pending_download
      selection_status: candidate
  selected_images:
    - filename: afl-mcg-main.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: none
      use_case: 主图首选，适合做总览封面
      source_page: https://commons.wikimedia.org/wiki/File:AFL_MCG.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/4/43/AFL_MCG.jpg
      license: CC BY 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/afl-mcg-main.jpg
      selection_status: selected
    - filename: pack-of-australian-rules-footballers.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 场上动作与规则感
      use_case: 动作图首选，表现争顶和身体对抗
      source_page: https://commons.wikimedia.org/wiki/File:Pack_of_Australian_rules_footballers.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/3/35/Pack_of_Australian_rules_footballers.jpg
      license: CC BY-SA 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/pack-of-australian-rules-footballers.jpg
      selection_status: selected
    - filename: attendance-afl-crowd.jpg
      topic_name: 澳式足球的球场氛围与观看场景
      subtopic_name: 看台氛围与球迷文化
      use_case: 看台氛围首选，适合说明现场规模和观众参与感
      source_page: https://commons.wikimedia.org/wiki/File:Attendance_afl.jpg
      direct_url: https://upload.wikimedia.org/wikipedia/commons/1/1e/Attendance_afl.jpg
      license: CC BY 2.0
      attribution_needed: yes
      local_save_path: packs/SE002/images/attendance-afl-crowd.jpg
      selection_status: selected
  license_notes:
    - 选中图全部来自 Wikimedia Commons，授权链路清晰，可追溯到原始文件页。
    - `afl-mcg-main.jpg` 与 `attendance-afl-crowd.jpg` 为 `CC BY 2.0`，发布时应保留署名与来源页。
    - `pack-of-australian-rules-footballers.jpg` 为 `CC BY-SA 2.0`，如果做明显改图或二次发布，应保留相应署名与分享相同方式的注意事项。
    - `crowd-watching-afl-brisbane-1947.jpg` 来自 Flickr Commons 的 “No known copyright restrictions” 体系，授权表达不如标准 CC 直接，因此只保留在候选区，不进入最终选图。
  image_notes:
    - 画面优先选择真实比赛与球场环境，不使用队徽特写或纯海报感图片。
    - 主图优先体现球场尺度和看台氛围，避免只剩局部动作。
    - 动作图优先突出 mark、争顶和身体对抗，方便呼应正文里的“速度感和身体性”。
    - 看台图优先体现观众密度和集体参与感，避免旅游视角或空场画面。
```

### 待确认项

- 无

### 下一步可用字段

- `image_sourcing`

## 04_review/review_checklist.md

### 输入

- `source_analysis`
- `content_strategy`
- `post_generation`
- `image_sourcing`

### 处理结果

```yaml
review_report:
  status: completed
  content_check: passed
  geo_scope_check: passed
  audience_fit_check: passed
  image_check: passed
  platform_check: passed
  issues:
    - 原文中的 2012 年球队会员数、球队热度等时间性信息未直接沿用。
    - 作者支持 Essendon 的主观立场已被降噪，不再作为中文稿主要叙述方式。
  revision_advice:
    - 如果后续做更长版本，可补一张规则示意图帮助零基础读者理解 mark 和 handball。
    - 若平台对图片署名展示有限，应在评论区或文末补齐来源与作者。
  rework_target: none
  reviewer_notes: 当前稿件忠于源主题，完成了第一人称向客观介绍的转换，地理偏置已收束为墨尔本案例，图片方案和正文匹配，允许进入 material_pack_spec。
```

### 待确认项

- 无

### 下一步可用字段

- `review_report`

## 05_output/material_pack_spec.md

### 输入

- `source_id`: `SE002`
- `post_generation`
- `image_sourcing`
- `review_report`

### 处理结果

```yaml
material_pack:
  path: packs/SE002
  schema_version: 1.1
  required_files:
    - post.md
    - meta.md
    - image_plan.md
    - notes.md
    - images/README.md
  review_status: completed
  completion_notes:
    - 已生成固定素材包五件套并补充 `platform_assets.md`
    - 已下载 3 张 selected images 到 `packs/SE002/images/`
    - 已新增 `workflow_outputs.md` 记录本次按流程执行的各阶段输出
```

### 待确认项

- 无

### 下一步可用字段

- `material_pack`

## 06_platform/platform_adaptation.md

### 输入

- `source_id`: `SE002`
- `material_pack`
- `review_report`
- `project_profile`
- `target_platforms`: `小红书图文 / 微信公众号短文 / 朋友圈长图文`

### 处理结果

```yaml
platform_assets:
  - platform_name: 小红书图文
    platform_title: 为什么很多澳洲人一到球季就离不开 Footy
    platform_summary: 这篇从澳式足球切入，不讲复杂规则，而是带读者看懂它为什么会变成澳洲周末生活、城市情绪和球迷身份认同的一部分。
    platform_opening: 在澳洲生活一段时间后，很难绕开一个词：footy。它不只是比赛，更像一种会进入城市节奏和社交话题的公共生活。
    platform_tags:
      - 澳式足球
      - AFL
      - 澳洲生活
      - 墨尔本生活
      - 在澳华人
    cover_image_suggestion: packs/SE002/images/afl-mcg-main.jpg
    caption_or_teaser: 看懂 footy，不只是懂规则，而是看懂一种澳洲本地的周末情绪和公共生活。
    posting_notes: 轮播建议三张图；封面可压一句短文案“球场，也是澳洲生活现场”；正文保持三段核心拆解即可。
    asset_path: packs/SE002/platform_assets.md
  - platform_name: 微信公众号短文
    platform_title: 从一场 footy 比赛，看懂澳洲体育文化为什么这么强
    platform_summary: 文章保留完整六段结构，适合偏解释型阅读场景，突出澳式足球背后的球迷文化、现场氛围和本地生活语境。
    platform_opening: 很多人刚到澳洲时，会先注意到天气、海边和城市风景；但真正进入本地生活后，常常会先被一种球场文化包围，那就是 footy。
    platform_tags:
      - 澳洲文化
      - 澳式足球
      - AFL
      - 在澳观察
      - 华人读本
    cover_image_suggestion: packs/SE002/images/afl-mcg-main.jpg
    caption_or_teaser: 不一定要成为球迷，先看懂为什么大家这么在意它，就已经是在读懂澳洲社会。
    posting_notes: 可保留英文全称首注；文末单列图片署名和来源；适合加一条“相关阅读”导向其他澳洲文化主题。
    asset_path: packs/SE002/platform_assets.md
  - platform_name: 朋友圈长图文
    platform_title: Footy 为什么在澳洲这么有存在感
    platform_summary: 用更短的文字说明澳式足球不只是比赛，而是很多人在澳洲日常里都会碰到的一种本地文化场景。
    platform_opening: 在澳洲生活久一点，就会发现很多人的周末是围着 footy 转的。
    platform_tags:
      - 澳洲生活
      - Footy
      - 在澳华人
    cover_image_suggestion: packs/SE002/images/attendance-afl-crowd.jpg
    caption_or_teaser: 看懂球场上的声浪和看台上的情绪，也是在看懂澳洲人的周末。
    posting_notes: 文案控制在 250 到 400 字更合适；封面图尽量选看台氛围图；署名可放在图片说明或评论区。
    asset_path: packs/SE002/platform_assets.md
core_message_consistency: 三个平台都保持同一核心结论，即 footy 的意义不只在规则和输赢，而在于它如何进入澳洲公共生活、球迷身份认同和周末节奏；平台差异只体现在开头力度、篇幅和语气上。
platform_publish_checklist:
  - 确认标题仍以“文化理解”而非“规则科普”作为主轴
  - 确认正文里把墨尔本写成案例，而不是替代全澳
  - 确认图片署名、来源页和授权类型能在发布端落地
  - 确认封面图优先使用总览图或看台氛围图，而不是单纯队徽或球员特写
```

### 待确认项

- 无

### 下一步可用字段

- `platform_assets`
