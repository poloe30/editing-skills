# 参考来源与适用边界

2026-12-28 初核，2027-01-01（v1.2.0 升级）补充核验。星数为查阅当时约数，不代表某条方法自动有效或全球排名。以下均为经独立消化与重构的迁移方法，不包含外仓可执行代码、提示词正文或整段翻译；标注每项的借鉴点与明确舍弃点。

| 资料 | 借鉴与迁移的思想 | 改造或明确舍弃 |
|---|---|---|
| [Generative Media Skills](https://github.com/calesthio/generative-media-skills)（Editing & Montage / Shot Direction / Performance Direction / Music Supervision） | 情感→叙事→注意力→节奏→连续性的分层决策思路；景别信息门控、表演四要素（目标/阻力/策略/节拍）；音乐 Cue 的戏剧任务与刻意缺席；独立评估维度意识 | 舍弃其庞大工程框架绑定与固定流程；动态权衡而非死板打分，保留实机真实性底线 |
| [Premiere Claude Bridge / Film Editing](https://github.com/koptsev63/premiere-claude-bridge/tree/main/skills/film-editing) | 将判断从镜头关系下探到具体剪口、视线落点、认知转折、动作临界点与镜头对语义 | 舍弃其宿主桥接工具耦合与固定数值权重；不设机械毫秒/帧数教条 |
| [True Story Video](https://github.com/EH-bitcoin/true-story-video)（Story / Audience / Edit Room） | 跨体裁叙事入口竞争、真实不确定性保留、去解说/去画面排查与更严谨的单变量首次观看者测试 | 与既有首看/A-B 融合，不另起一套平行试映表；不虚构留存统计 |
| [Agent Skill · Dramaturgy](https://github.com/NobodyWasStark/agent-skill/blob/main/video/references/dramaturgy.md) | 将人物欲望、阻力、空间几何、站位距离与视线压力转化为戏剧调度 | 严格限定于虚构或明确演绎场景，禁止在纪实与游戏实机中伪造内心策略 |
| [Ripple](https://github.com/conmeara/ripple)（SKILL / QA Reviewer） | 导演参考与反参考并列、明确的长期审美方向与经确认的工作记忆 | 坚持默认新旧片隔离，只有用户显式确认的偏好才跨片保留 |
| [Video Director Skill / Taste](https://github.com/rsmed31/video-director-skill/blob/main/skills/video-director/references/taste.md) | 把能量、运动、密度等可见/可听变量浓缩成独特表达命题与竞争路线 | 既有素材/音乐不可替代性测试直接沿用，不重复堆砌同类检查 |
| [Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator/blob/main/.claude/skills/seedance-storyboard-generator/SKILL.md) | 从主要矛盾和结尾悬念组织分镜，分离人物、道具与场景准备 | 短剧固定时长与机械反转频率不套到音乐片或纪实作品 |
| [Storyboarder](https://github.com/wonderunit/storyboarder) | 低成本画出、播放、交流、改顺序，先暴露叙事漏洞 | 本地实机另做原速有声验证，静帧故事板无法验证手感 |
| [BigBanana AI Director](https://github.com/shuyu-labs/BigBanana-AI-Director) | 制作前分离叙事、资源、一致性与起落幅衔接 | 原有实机直接保真，生成只补拍不到的动作 |
| [waoowaoo](https://github.com/waooAI/waoowaoo) | 按用途区分参考与素材，在同一项目中反复核对版本 | 只借鉴制片协作，不导入第三方服务与账号 |
| [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL)（Editing & Assembly / Sound & Dialogue） | 人物关系、潜台词、声音空间、对白与环境声连续性 | 舍弃按平均镜长反推镜数、通用帧数与裁掉动作的做法 |
| [Adobe 剪切类型](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film) · [L/J-cut](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film/l-and-j-cut.html) | 剪口术语核对与声音提前/延后两种方向 | 明确跨事件原声误归属风险 |
| [Criterion 塔蒂喜剧评论](https://www.criterion.com/current/posts/3339-jacques-tati-things-fall-together) | 把声音、动作持续时间与画面边缘行为纳入喜剧调度 | 首看漏掉线索时改调度，不怪观众没看清 |

跨片复用观察、仲裁与验证方法。具体歌名、角色解释、授权和时码留在本片。
