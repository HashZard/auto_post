schema_version: 1.1
source_id: SE002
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
