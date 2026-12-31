# Polo 剪辑 Skills

一段录像值得留下的，可能是开枪前的半秒，也可能是主角落水后队友还在忙的那两步。这三套中文 Skill 帮你找出那一刻，再决定从哪里切、留什么声音、怎样验证观众看懂了。

| 要做什么 | 入口 | 从这里试 |
| --- | --- | --- |
| 选故事、改粗剪、精剪剪口与声音导演 | [制片导演](skills/producer-director/SKILL.md) | [决策仲裁与剪口](skills/producer-director/references/cut-decisions.md) · [摄影与表演](skills/producer-director/references/shot-and-performance.md) · [手法目录](skills/producer-director/references/methods.md) |
| 看懂对战走位、交锋、回放和 HUD | [喷喷对战](skills/splatoon-edit/SKILL.md) | [视角练习](skills/splatoon-edit/references/scenes.md) · [逐帧核对](skills/splatoon-edit/references/time.md) |
| 整理鲑鱼跑素材，分清救场、交蛋和团队结果 | [喷喷打工](skills/splatoon-salmon-edit/SKILL.md) | [局势手册](skills/splatoon-salmon-edit/references/field-guide.md) · [素材编排](skills/splatoon-salmon-edit/references/footage.md) |

## 在 Codex 里使用

1. [下载 v1.2.0](https://github.com/poloe30/editing-skills/archive/refs/tags/v1.2.0.zip) 并解压。先阅读 [使用许可](LICENSE)。
2. 把 `skills` 内的三个文件夹放到剪辑项目的 `.agents/skills/` 下，保持三个目录并列。已有同名技能时先对照，避免覆盖自己的改动。详见 [Codex 官方说明](https://developers.openai.com/codex/skills/)。
3. 在该项目中打开 Codex，输入下列任一条。若暂时看不到，重启 Codex 再试。也可直接阅读各篇文档，用作剪辑检查表。

```text
$producer-director 我想剪一段“越帮越忙”的喜剧。先给两种开场，再告诉我各自缺哪一个能证明人物动机的镜头。先不动工程。

$splatoon-edit 同一段交锋有第一视角和回放。请按时间列出我能看到的、观众先看到的和仍无法确认的，再给两个切回第一视角的候选点。

$splatoon-salmon-edit 最后五秒有队友变圈，计数也跳了。帮我分开投蛋、交付、救人和过波的证据，保留能听出险情的原声。
```

### 没有录像也可以试

给导演这样一段文字练习。甲把门顶住等乙搬箱子。乙放下箱子帮甲扶门。两个人都站着，箱子没动。请分别试着在乙伸手前和两人站定后切到箱子，比较观众在哪一刻明白笑点。

实际看听和导出取决于使用环境与授权。这个仓库提供工作方法和本地分析脚本，不包含剪辑软件、视频、音乐、模型、私有工程或账号。只有文字材料时，结论应标明依据和待核项目。

### 可选的逐帧检查

把[示例表](skills/splatoon-edit/references/time.md)中的 CSV 存为 `cut.csv`，在 `skills/splatoon-edit` 目录中用 Python 3 运行。脚本仅使用标准库，读取本地 CSV。

```sh
python -B scripts/trace_cut.py cut.csv --rates A=60 B=60
```

示例中先出现 B，再由 A 和 B 共同占用一帧，最后只剩 A。表格反映的是时间线引用关系，画面是否被遮挡仍需看实际成片。

### 独立导演能力评测集（隔离于运行时技能）

仓库根目录 [evals/director/](evals/director/README.md) 包含 12 类去标识盲测案例、7 维 100 分加权 Rubric 与双盲打包/解盲脚本（`evals/director/scripts/run_blind_pack.py`），用于在相同模型与素材条件下横向对比无 Skill、`v1.1.1`、外部对照 Skill 与 `v1.2.0`。评测答案仅存放于隔离目录，不进入运行时技能上下文。

## 版本与使用范围

当前版本 **v1.2.0**（导演决策仲裁、精剪剪口、摄影与表演、声音导演、跨体裁叙事与 12 类独立能力评测升级版；旧版 `v1.0.0`、`v1.1.0`、`v1.1.1` 标签保留）。采用手动发布，已下载的副本不会自动更新。引用具体版本时请保留版本号。

* **v1.2.0 更新要点**：新增导演决策冲突仲裁与微观六切点剪口体系（`cut-decisions.md`）；新增按需加载的摄影、空间调度与表演指导专章（`shot-and-performance.md`）；将 `music.md` 升级为涵盖声源视角、静默与撤乐决策的声音导演规范；扩充跨体裁叙事、长篇段落依赖、审美命题/反参考与单变量盲测实验规范；巡检并隔离通用与游戏专项作用域；在 `evals/director/` 建立 12 类独立双盲能力评测套件。**说明**：本版本为技能规范架构升级，尚未完成等条件多模态实测，不做百分比提升声明。
* **v1.1.1 更新要点**：将“禁止同类特效重复”细化为禁止无新意换皮套用、允许带新含义的叙事动机回返；将高规格 MAD 复杂计算演出从通用导演规范下沉至游戏专项，避免限制纪实/原声短片发挥；显式补齐逐段变速逐段回看与 WIPEOUT 实际留屏时间核查。
* **v1.1.0 更新要点**：确立跨技能单一事实来源（交付/保帧/特效去重/三层配乐/喷喷共用视觉规范不再多处拷贝）；为三套技能新增“按阶段按需查阅路由表”以降低上下文负担；将 `splatoon-edit/SKILL.md` 瘦身约 60%，消除内部重复段落。

**采用 [CC BY-NC-SA 4.0（署名-非商业性使用-相同方式共享 4.0 国际许可）](LICENSE)。**

* **允许**：个人免费学习、使用、复制、运行、修改与免费分享（须保留作者署名 `poloe30`、原仓库链接及本许可；修改后的版本须同样以 `CC BY-NC-SA 4.0` 分享）。
* **禁止未经授权商用**：不得用于售卖、付费分发、打包收费、商业接单/客户交付、付费课程或集成到商业收费产品与服务；如需商业授权，请通过作者 GitHub 主页联系获取书面许可。
* **说明**：使用者基于本方法独立创作的原创视频作品版权归创作者本人所有。本项目为非官方创作，与任天堂无隶属关系；第三方资料与链接权利归原权利人所有。
