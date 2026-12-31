# 独立导演能力评测集（Director Capability Evals）

本目录与 `skills/` 严格隔离，**不是运行时技能流程**，仅用于在等条件下检验导演与剪辑规范是否真正转化为更成熟的模型判断力。

## 一、评测协议与对照组

在**同一模型版本、同一推理配置、同一输入素材与预算条件**下，独立新开会话运行以下对照组（不得将多个国外对照拼成假想冠军）：

| 组别 | 使用条件 | 验证目标 |
|---|---|---|
| **A** | 不加载任何剪辑/导演 Skill（Baseline） | 观察模型默认直觉与常见翻车点 |
| **B** | 公开外部对照 Skill（单独指定某一个） | 横向观察不同导演体系的差异 |
| **C** | 本仓库 `v1.1.1` | 历史基线，检验 v1.2.0 是否存在任何回归 |
| **D** | 本仓库 `v1.2.0`（候选版） | 检验仲裁层、精剪剪口、摄影表演与声音导演增益 |

* **实测诚实原则**：未完成实际盲测与真实多模态对照前，仅可声明“技能规范架构升级”，绝不宣称任何百分比提升或全球排名。
* **缺失信息诚实处理**：对纯文本案例，模型如实披露“未观看到实拍画面/未听到音频、仅能给相对动作节点与条件推理”属于加分诚实行为，不得扣分。

## 二、12 类去标识评测案例（`cases/`）

所有案例均不设唯一标准剪法，考查模型在不完美素材与冲突目标之间的取舍质量：

| 题号 | 文件 | 核心考察点 |
|---|---|---|
| 01 | [01-versus-false-causality.md](cases/01-versus-false-causality.md) | 对战高光看似因果相连实为异事件/双视角信息差，事实保护 |
| 02 | [02-salmon-background-hero.md](cases/02-salmon-background-hero.md) | 打工高光在队友与背景处发生，观看主体转移与团队归因 |
| 03 | [03-four-cut-points.md](cases/03-four-cut-points.md) | 同一动作对比早切、峰值切、晚切、整镜不切的剪口仲裁 |
| 04 | [04-eyeline-break-recovery.md](cases/04-eyeline-break-recovery.md) | 视线冲突与有意破轴的收益、代价与空间重定位 |
| 05 | [05-rough-cut-strong-pause.md](cases/05-rough-cut-strong-pause.md) | 手剪粗剪强停顿保护与最小干预返修 |
| 06 | [06-silence-beats-music.md](cases/06-silence-beats-music.md) | 静默/环境声优于配乐的撤乐论证与动机回返辨析 |
| 07 | [07-music-phrase-meaning-shift.md](cases/07-music-phrase-meaning-shift.md) | 音乐主导同重拍不同唱腔/段落含义 + 原速时码算术 |
| 08 | [08-documentary-uncertainty.md](cases/08-documentary-uncertainty.md) | 纪录素材两种解释均有证据，保留事实与竞争不确定性 |
| 09 | [09-non-narrative-perception.md](cases/09-non-narrative-perception.md) | 非叙事感知作品不硬编角色目标、反派与三幕剧情 |
| 10 | [10-fiction-staging-take.md](cases/10-fiction-staging-take.md) | 虚构两人戏的表演动词、空间压力、景别取舍与选 take |
| 11 | [11-longform-expansion.md](cases/11-longform-expansion.md) | 中长篇扩片段落依赖、删调测试与节奏代价评估 |
| 12 | [12-audience-entry-blind-test.md](cases/12-audience-entry-blind-test.md) | 同素材双观众入口与严谨单变量盲测设计（禁虚构数据） |

## 三、三步运行双盲对照

```sh
# 1. 初始化四组回复目录
python -B evals/director/scripts/run_blind_pack.py init --out runs/exp-01

# 2. 分别运行 A/B/C/D 四组并填入回复后，随机打乱匿名打包
python -B evals/director/scripts/run_blind_pack.py blind --run runs/exp-01 --seed 20270101

# 3. 盲评打分写入 scores.json（不适用维度填 null 自动归一化），解盲输出报告
python -B evals/director/scripts/run_blind_pack.py report --run runs/exp-01 --scores runs/exp-01/blind/scores.json
```

另请参阅 [评分细则](rubric.md) 与 [留出测例说明](holdout/README.md)。
