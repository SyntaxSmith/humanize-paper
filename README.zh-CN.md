# Humanize Paper

[English](README.md) | [简体中文](README.zh-CN.md)

一个面向 Codex 的学术论文重构与去 AI 味 skill。它的目标不是把句子“润色得更像人”，而是让论文重新呈现研究者真实的科学推理。

`humanize-paper` 支持中英文稿件，主要面向机器学习、人工智能和科学方法类论文。它既能重建完整稿件的论证，也能处理通常被称为“AI 写作痕迹”的具体问题。修改过程中，原稿的证据、命题、数字、引用、公式和术语默认受到保护。

## 为什么需要这个 skill

生硬的学术稿件通常不只是用词问题。删掉 `delve`、`pivotal` 或 `it is worth noting` 并不能解决以下缺陷：

- 先介绍组件，后解释为什么需要这些组件；
- 按照代码实现或实验执行顺序叙述，而不是按照科学推理组织；
- 主结果、工程检查和复现细节占据相同篇幅；
- control 与它要排除的 alternative explanation 相互分离；
- 真实边界被藏进通用的 limitations 段落；
- 全文反复使用工整的微型模板，核心 thesis 却仍不清楚。

面对完整稿件，`humanize-paper` 会先恢复科学论证。只有当动机、thesis、证据层级、章节职责以及命题之间的关系稳定后，才进入句段级改写。

## 它会修复什么

### 全文级论证问题

- 动机缺失或前后倒置：先给方案，后补问题。
- 章节像项目日志、代码调用路径或实验队列。
- 把并列观察写成因果或递进结论。
- control、negative result 和适用边界放在无法体现其科学作用的位置。
- Abstract、Introduction、Methods 和 Results 重复同一份组件清单。
- 复现配方或实现检查淹没主科学证据。

### AI 式语言与表达形状

- `delve`、`pivotal`、`landscape`、`underscore`、`plays a crucial role`、`it is worth noting` 等套话。
- 重复的段落微模板、标签式段首、自动生成的 `taken together` 段尾和机械连接词。
- 空洞对立和伪深刻感，例如 “not merely X, but a fundamentally new way of Y”。
- 过密的防御性 hedge，例如反复使用 `we do not claim`、`our goal is merely`，或在直接结果外叠加 `seem`、`suggest` 和 `may`。
- 装饰性比喻、宣传性形容词和缺乏证据的领域级影响宣称。
- 每段固定出现破折号、分号或三项排比等机械标点形状。
- 中文稿件中的高频否定—对照句架、对仗排比、抽象名词堆砌、填充短语和滥用 `——`。

### 泄露到论文中的内部工件

- `config_A2`、`run_v3_final`、`Experiment Set Gamma` 等内部实验代号。
- checkpoint 名称、W&B 或 Slurm ID、机器名、绝对路径、内部版本史和调试残留。
- 不符合社区习惯的命名，以及掩盖真实操作的临时模块名称。

skill 不会盲目重命名这些工件。如果现有材料不足以确定两个内部代号各自对应的科学条件，它会报告未解决的 artifact identity，而不是猜测。

## 工作方式

```text
原始稿件
    ↓
内容清点与 reverse outline
    ↓
工作性 thesis、motivation chain 与 argument graph
    ↓
证据层级与 section contracts
    ↓
仅执行有明确诊断依据的结构修改
    ↓
语言、节奏、术语与内部工件清理
    ↓
论证审查与 invariant 检查
```

整个过程遵循三个原则：

1. **先重建论证，再润色语言。** 论文应服从科学论证的依赖顺序，而不是项目执行历史。
2. **保护认识论含义。** 更流畅的表达不构成强化 claim、删除限制、把相关改成因果或扩大引用范围的许可。
3. **只做有依据的最小干预。** 允许结构重建不等于必须重写。若原稿结构健全，skill 会保留结构，只执行必要的局部修改。

## 编辑权限

| 输入 | 结构权限 | Claim 权限 |
|---|---|---|
| 一个段落或小节 | 局部改写，不推断全文结构 | 锁定 claim |
| 完整稿件 | 仅在诊断出具体缺陷时跨段、跨节重构 | 锁定 claim |
| 完整稿件与独立证据 | 允许重构，并在证据边界内校准 claim | 所有变化不得超过所提供的证据 |

默认的 locked 策略会保留事实、否定、modality、scope、novelty、比较方向、聚合口径、数字、公式、citation key、数据集名、模型名和正式术语。

这会约束一些看似简单的改写：`The model may improve accuracy` 不能变成 `The model improves accuracy`；`within 0.5 points` 不能被静默改成 `matches`；更高的平均值也不能在缺少逐次实验结果时变成 `consistently better`。

## 它不做什么

`humanize-paper` 不是 AI 检测器规避工具。它不输出“AI 概率”，不针对检测器优化文本，不主动插入错误，也不会通过刻意口语化或编造个人经历来“装得像人”。它同样不会虚构证据、机制、引用、baseline、限制或实验条件。

单个词或偶然出现的句型不构成 AI 写作证据。诊断层只把重复、空载或与证据不匹配的模式列为修改候选；科学含义始终高于风格统计。

## 安装

```bash
git clone https://github.com/SyntaxSmith/humanize-paper.git ~/.codex/humanize-paper
mkdir -p ~/.codex/skills
ln -s ~/.codex/humanize-paper/humanize-paper ~/.codex/skills/humanize-paper
```

如果将仓库克隆到其他位置，请把其中的 `humanize-paper` 目录链接到 `~/.codex/skills/`。

## 使用

重构完整稿件：

```text
使用 $humanize-paper 重构并修改这篇稿件。保留原有 claim 和证据，并报告无法解决的 claim–evidence mismatch。
```

局部改写：

```text
使用 $humanize-paper 修改这一节，不要改变 claim、scope、modality、引用、数字和术语。
```

只做诊断：

```text
使用 $humanize-paper 诊断这篇稿件。区分全文结构问题和语言层模式，暂时不要改写。
```

对于“humanize paper”“rebuild the narrative”“improve the logic”“去 AI 味”或“润色成人写的”等学术写作请求，Codex 也可以自动选择该 skill。

## 包含的工具

- [`SKILL.md`](humanize-paper/SKILL.md)：工作流、权限、停止条件与输出契约。
- [`signal-catalog.md`](humanize-paper/references/signal-catalog.md)：结构、修辞和分布层诊断信号。
- [`community-lexicon.md`](humanize-paper/references/community-lexicon.md)：社区术语、内部工件清理和中文写作 pattern。
- [`manuscript-reconstruction.md`](humanize-paper/references/manuscript-reconstruction.md)：论证重建与章节路由。
- [`diagnose.py`](humanize-paper/scripts/diagnose.py)：只定位候选、不输出 AI 分数的标准库诊断脚本。
- [`verify_invariants.py`](humanize-paper/scripts/verify_invariants.py)：检查受保护 span 与语义风险标记的变化。

运行测试：

```bash
python3 -m unittest discover -s humanize-paper/scripts -p 'test_*.py'
```

Invariant checker 是 failure shield，不是语义等价证明。即使脚本未发现问题，仍需人工核对术语、命名实体、citation scope 和 discourse relations。

## 许可证

[MIT](LICENSE)
