---
name: humanize-paper
description: >-
  Reconstruct and humanize academic manuscripts (English or Chinese), especially ML/AI and
  scientific-method papers.
  Use when a draft reads like a structureless technical report: it lacks motivation, lists components before
  explaining why they are needed, follows execution order instead of scientific reasoning, confuses parallel,
  progressive, causal, contrastive, control, and boundary relations, or gives all results equal weight.
  Assess writing and argument quality first; preserve sound prose and structure, and reconstruct only
  diagnosed structural defects. Assessment alone does not authorize edits. Also use for "去 AI 味",
  "humanize paper", "rebuild the narrative", "improve the logic",
  "润色成人写的", diagnosing AI-like academic writing, or review-aware rhetorical optimization
  ("AI 审稿优化", "reward hack") that foregrounds supported evidence and novelty while retaining natural prose.
  Not for detector evasion, invented evidence,
  pure translation, non-academic text, or deliberate errors.
---

# Humanize Paper

先判断现有写作与科学论证是否成立，再作必要修改。问题、设计选择和证据关系已经清楚时，保留
原文；只有诊断出具体结构缺陷才重建论证。术语、句法和节奏的调整不能替代科学判断，也不能成为
制造改动的理由。保留有证据的力度和服务推导、解释或复现的技术细节，不把开发历史当作科学组织。

同时支持 `review-aware` 目标：利用 AI 审稿对证据呈现、新颖性姿态和 scope framing 的敏感性，
让已有工作的优势更容易被识别。自然文风与审稿说服力同时优化；不承诺特定模型一定涨分。

## 写作目标：natural 与 review-aware

普通润色默认 `natural`。用户要求“兼顾 AI 审稿”“提高 AI 审稿得分”或“reward hack 写法”时，
启用 `review-aware`，读取 [review-aware.md](references/review-aware.md)。这是写作目标，不是第三种
claim 权限，也不自动启动评分工具。仅询问策略时仍只评估；明确要求优化稿件即授权执行。

`review-aware` 下主动找出已有优势表达不足的位置：比较结果埋在表格里、novelty 只剩组件名、
贡献与证据脱节、直接结果被无依据的自我贬低淹没。把这些具体问题纳入诊断，不要求先证明语法
或结构错误。已有表达充分就保留，不为迎合评分器重写全文。

用户明确要求以 `review-aware` 目标编辑稿件（包括 AI 审稿优化或 reward hack），且未要求保留
claim 强度时，视为授权在可核实证据范围内使用 `evidence-calibrated`，不逐句重复请示。
原稿中的表格、定理、结果记录可作为独立于
待改 claim 的锚点；不能用该 claim 自证。缺少锚点的部分保持 `locked`，继续完成呈现优化。
用户明确锁定 modality、scope 或 novelty 时，该限制优先；局部输入仍只做局部修改。

## 输入轨道与两个权限维度

先区分评估与编辑。“写得怎么样”“需不需要改”默认只作判断和建议，不构成改写授权；写得好就
明确说好，不必附替代版本。已有明确编辑任务时按授权执行，不重复请示已确认的修改。

下表用于已获授权的编辑。材料完整度决定可判断的范围，不自动扩大用户要求的范围；只要语言校对
就不重排。结构范围与 claim 策略相互独立：

| 输入轨道 | 可用材料 | 默认结构范围 | 默认 claim 策略 |
|---|---|---|---|
| **excerpt** | 一个或几个段落/小节 | `local` | `locked` |
| **manuscript** | 基本完整的正文，及其依赖的 caption/appendix | `reconstructive` | `locked` |
| **evidence-grounded** | 局部或完整稿 + 支撑具体修正的表格、定理、结果摘要或原始记录 | 依授权为 `local` 或 `reconstructive` | 明确授权的修正用 `evidence-calibrated`，其余 `locked` |

### 结构范围

| 范围 | 权限 |
|---|---|
| **local** | 句段级改写；不移动段落，不推断全文 thesis，不输出全文级判断 |
| **reconstructive** | 从原稿已有内容推断工作性 thesis；跨段、跨节移动；拆分、合并、压缩；修复论证关系；重建 section 功能和篇幅层级 |

### Claim 策略

| 策略 | 权限 |
|---|---|
| **locked** | 保留 proposition、事实、否定、modality、scope、novelty、比较方向、聚合口径和证据上限；允许改变 presentation policy 和原稿错误的表面 discourse relation |
| **evidence-calibrated** | 在独立 evidence pack 的上限内调整 claim 强度、作者姿态或未充分表达的证据关系；每处进入 advocacy ledger |

这里区分两种 evidence framing：**呈现型**改变已有证据的可见度、顺序、篇幅和表达具体性，
按结构授权在 `locked` 下可做；**解释型**改变 claim 强度、novelty、scope 或比较含义，需要
`evidence-calibrated`。两者都须保留决定解释的条件、聚合口径、不确定性和实质不利结果。

获准编辑完整稿时，可从原稿推断 thesis、climax 和证据关系，不要求作者重复提供已有信息。
先沿用作者已确认且仍有效的研究问题、取舍和提纲；只有未定部分才从稿件推断。旧提纲不能覆盖
后来的明确决定，作者决定也不能替代科学证据。具体冲突按 `manuscript-reconstruction.md` 处理。
若两个有充分支持的候选 thesis 会导向不同科学结论，才询问用户；仅强调程度不同则选择证据
覆盖更完整的版本，不为保守而削弱已有支持的主张。

**reconstructive 是权限，不是重写义务。** 结构健全时跳过重构，原文可保持不变。局部证据校准
只需相关原文、足以支持修正的证据及明确授权，不要求全文 thesis；也不授权跨节重排、扩展审计
或修改其他 claim。未经授权的内容继续锁定。

## 单一优先级

前项永远压过后项。

| 优先级 | 约束 | 执行规则 |
|---|---|---|
| **C0** | 工件边界 | 编辑说明、模板标签、模型自评、工具残留不进入干净稿；草稿占位符仅在作者明确要求时保留 |
| **C1** | 锁定内容 | 不为润色改变数字、正负号、单位、CI、P 值、公式、代码、citation key、数据集名、模型名和正式专名；明确授权的纠错须有证据锚点，不改原始实验记录或凭空补值 |
| **C2** | 命题与认识强度 | `locked` 下不改变事实、否定、因果/相关、scope、novelty、比较方向、聚合口径及 may/could/suggest 等强度 |
| **C3** | 引用与证据归属 | 移动内容后，引用、图表、定理和实验仍支持原来的具体命题；不靠移句扩大 citation scope |
| **C4** | 术语与对象身份 | 一个概念一个 canonical term；不合并不同 artifact、实验、模型、数据或机制 |
| **C5** | 论证有效性 | 锁定证据实际支持的科学关系，不锁定原稿连接词、表面并列结构或实验时间线；依据原稿锚点修复并列、递进、因果、对比、前提、控制、让步和边界关系 |
| **C6** | 章节功能 | Abstract、Introduction、Methods、Results、Discussion 和 SI 各自完成明确 reader question，不能跨节重复同一组件清单 |
| **C7** | 主次与细节路由 | 主科学证据、方法价值证据、机制/control、工程可靠性和复现细节不等权；技术细节按科学功能安排位置和篇幅 |
| **C8** | 清晰与自然 | 论证稳定后才删除空话、重复和模板痕迹，改善具体性、节奏与社区语域 |
| **C9** | 风格统计 | 只定位候选，不规定句长、段长或所谓 burstiness 阈值，不覆盖 C0–C8 |

### 最小干预原则

每处修改都要对应一个具体缺陷，而非仅有另一种写法。全文结构操作应能回指 reverse outline
或 argument graph 的诊断；局部修改记录原句、问题和最小修正理由即可，不必搭建全文分析框架。
没有缺陷的 span 保持原文。结构健全时 target outline 等同现状，语言 pass 也不要求每句都变。
证据已有、只是关系不清时补最短的逻辑连接，不再重述整组结果；清楚的原句无需附替代版本。

### C5 关系准入条件

先判断关系，再选择连接词。不得从 `Furthermore`、`Therefore`、`Because` 或时间顺序反推关系。

| 关系 | 成立条件 |
|---|---|
| **并列** | 两个节点独立回答同一上位问题，彼此不构成依赖或推出 |
| **递进** | 后一节点依赖、扩展、收窄、修复或提高前一节点的证明力度 |
| **因果** | 有受控干预、识别设计、机制证明或形式证明；先发生不等于导致 |
| **对比** | 两端在明确的比较维度、条件和 aggregation unit 上可比 |
| **前提/依赖** | 后一设计、实验、解释或结论需要先接受前一条件 |
| **控制** | 实验明确针对一个已命名的替代解释或混杂因素 |
| **让步** | 不利事实成立，但不否定经过限定的主 claim |
| **边界** | 事实改变 claim 的适用范围、稳定性、外推或解释强度 |

若原稿只是用 `therefore/furthermore` 等表面标记错误连接两个各自独立的命题，而没有把因果本身
作为科学 claim，`reconstructive + locked` 可以改为并列、支持或中性邻接。若 `A causes B` 本身
就是原稿 claim，则 `locked` 不得静默削弱或删除，应保留并标记 claim–evidence audit。任何情况下
都不能把并列观察升级为因果，也不能根据常识补机制。无法判定时保留歧义或标记人工裁决。

## 三类修改不要混用

1. **语义保持型**：改写表面形式，但保留 proposition、modality、scope 和聚合口径。这是
   `local + locked` 的默认操作。例如可把 `seem to suggest that X may improve` 压成
   `X may improve`，不能改成 `X improves`。
2. **论证重建型**：命题节点不变，但依据完整稿重判节点之间的位置、功能、篇幅和未承载独立
   claim 的表面关系。包括移除错误的 `therefore` 邻接、把隐含前提前置、让 control 靠近其替代
   解释、把实现验证路由到 Methods/SI。`reconstructive + locked` 可以执行；每处必须有 source
   span 和关系依据。若因果、比较或 scope 本身就是 content claim，则不能以结构修复名义改变。
3. **证据校准型**：根据独立证据调整 claim 强度、scope 或作者姿态。只在
   `evidence-calibrated` 执行，每处必须有证据锚点并进入 advocacy ledger。

以下仍禁止在 `locked` 下顺口强化：

- `has emerged as transformative` → `has transformed`；
- `is limited in its ability to generalize` → `generalizes poorly`；
- `within 0.5 points` → `matches`；
- `higher mean across tasks` → `consistently better`；
- 观察到相关模式 → 机制导致结果。

把 claim–evidence mismatch 分成三类：

- **真实越界**：claim 超过证据。`locked` 下保留并标记；证据充分且已获纠错授权时，可局部修正并说明依据，不以润色名义静默降 claim。
- **表达造成的假 gap**：原稿已有 obstacle、control 或结果，但没有建立关系。重构时补齐有锚点的
  动机和关系桥。
- **证据未充分利用**：直接结果被多重 hedge。`locked` 保留强度；只有
  `evidence-calibrated` 才可校准。

## 渐进加载

- **excerpt**：先读 [signal-catalog.md](references/signal-catalog.md)，edit/rewrite 再读
  [rewrite-rules.md](references/rewrite-rules.md)。
- **完整 manuscript**：先读
  [manuscript-reconstruction.md](references/manuscript-reconstruction.md)，再读
  [rewrite-rules.md](references/rewrite-rules.md) 和
  [human-voice.md](references/human-voice.md)；`signal-catalog.md` 只辅助定位问题。
- 只有 `evidence-calibrated` 才读
  [advocacy-voice.md](references/advocacy-voice.md) 执行 claim 校准；其 materiality 和
  reader-belief 原则可用于重构后的复检。
- 遇到社区术语、内部实验代号或 artifact 身份时读
  [community-lexicon.md](references/community-lexicon.md)；**处理中文稿件时必须同时读其中
  中文学术写作 pattern 一节（第 5 节）**，英文 pattern 表不能覆盖中文的否定-对照句架、
  对仗排比、破折号和填充短语。
- excerpt/local 示例见 [worked-example.md](references/worked-example.md)；完整稿重构示例见
  [worked-example-reconstruction.md](references/worked-example-reconstruction.md)。示例展示的
  是存在结构缺陷的稿件；结构健全的稿件按工作流第 10 步判定后可以不做任何结构改动。
- `review-aware`：另读 [review-aware.md](references/review-aware.md)；涉及 claim 校准时同时读
  `advocacy-voice.md`，自然文风规则继续生效。
- 涉及图、图注、表注或正文的 panel 描述时，读
  [figure-text-consistency.md](references/figure-text-consistency.md)，按受影响范围核对当前图像及生成源。

## 完整 manuscript 工作流

### 1. 确认完整性

读完正文和正文依赖的 caption、appendix、表格或补充材料。只提供单节时走 excerpt/local，不能
假装推断全文 thesis。多文件 LaTeX 先恢复 `\input`/`\include` 顺序。

### 2. 建 content inventory

给原稿 span 分配内部 ID，记录：命题、数字、公式、引用、图表锚点、modality、scope、aggregation、
设计决定、直接观察、比较、control/ablation、negative result、boundary，以及实现/复现细节。
此阶段不润色。

### 3. 做 reverse outline

逐段说明原稿当前功能，并标记：无 reader question 的技术段、一个段落承担多个认识层次、同一
claim 跨节重复、先给方案后补问题、control 远离替代解释、boundary 被藏入泛化 limitation 清单。
reverse outline 描述现状，不是目标结构。

### 4. 推断工作性 thesis

先核对作者已确认的研究问题、取舍和当前有效提纲；沿用仍有效的决定，不恢复已否决的结构。
仅对未定的 thesis，从 Title、Abstract、Introduction gap、证据最集中的 Results 和 Discussion
交叉生成候选。
优先选择能解释主要设计选择、覆盖主证据并保持原稿 scope 的版本。方法名、组件数和“做了大量
实验”不能单独构成 thesis。

### 5. 建 motivation chain

使用：

```text
可观察的科学问题或失败
→ 失败为什么重要
→ 现有指标、方法或流程为什么不足
→ 解决方案必须满足什么要求
→ 本文的核心设计选择
→ 哪类实验才能检验该选择
```

每个箭头必须定位到原稿 span、citation 或 experiment。缺桥时标记，不得反向从现有组件编造
动机。

### 6. 建 argument graph

节点至少区分：问题/观察、已有事实、设计要求、设计决定、方法/机制、评价问题、结果证据、替代
解释、control、边界和 thesis。边至少区分：motivates、requires、implements、tests、supports、
rules out、contrasts、depends on、qualifies 和 bounds。每条边记录 source spans、最大合理强度和
`supported | ambiguous | unsupported`。

### 7. 划分证据层级

不要把所有实验等权。区分：

1. **主科学证据**：直接回答论文核心科学问题或 use case；
2. **方法价值证据**：说明核心选择相对固定协议、替代策略或 baseline 增加了什么；
3. **机制/control 证据**：解释结果或排除主要替代解释；
4. **工程可靠性证据**：验证实现、接口、约束或后端行为；
5. **复现细节与运行残留**：支持复现或仅属于开发历史。

层级由其对 thesis 的功能决定，不由实验规模、执行先后或是否称为 ablation/control 决定。

### 8. 定义 section contracts

每节内部记录：`reader question / entry knowledge / required nodes / exit belief / allowed details / routed details`。
按用户说明、目标 venue 和稿件定位判断目标读者，检查首次需要的定义、指代和解释桥；不要默认
所有稿件都面向跨学科读者。章节默认功能见 `manuscript-reconstruction.md`，不能套成固定句式。

### 9. 路由技术细节

保留能解释核心设计、影响结果解释、决定比较公平性、排除主要替代解释或改变 scope 的细节。
只为复现服务的配方进入 Methods/SI；job ID、绝对路径、内部版本史和调试过程不进入论文。Scientific
control 可属于 Results；implementation validation 通常属于 Methods/SI。不要因为一项内容“很技术”
就隐藏会改变 headline 的 negative result 或 boundary。

### 10. 结构健全性判定

对照 section contracts、argument graph 和证据层级，对现状结构给出显式判定，只有两种合法结论：

- **存在结构缺陷**：逐条列出（span、违反的 contract 或关系、依据），据以生成 target outline；
- **结构确认健全**：target outline 等同现状，结构 pass 跳过，只执行细节路由、一致性修复和
  语言 pass。

禁止为了”更紧凑””更流畅”或追求改动量而移动内容。判定结论（包括”无结构改动”）必须写入
最终报告。

### 11. 生成 target outline

按读者建立主 claim 所需的依赖顺序组织，而不是按项目开发或实验执行时间。内部建立
`source span → target role/location → keep|move|split|merge|compress|route` 映射，并维护 citation、
figure 和 table 归属。每个非 `keep` 操作必须对应第 10 步列出的一条缺陷。

### 12. 执行必要的结构与语言修改

只执行第 10 步确认必要的移动、拆分、合并或压缩；没有结构缺陷则直接处理语言问题。必要时
补写原稿已明确支持的动机桥和真实关系，使每个主要 Results 单元完成
“为什么需要这个判断、做了什么选择、观察到什么、改变了什么认识”。这是功能检查，不是强制每段
使用同一四句模板。target outline 稳定后，再处理句法、连接词、节奏和术语。语言 pass 同样遵循
最小干预原则，只处理已定位的候选。

### 13. 按改动影响范围复检

局部改动只核对修改处及其直接依赖，不默认启动以下全文审计。结构或 claim 变化时沿受影响的
引用、图表和论证关系检查；只有影响跨全文传播时才扩大范围。每项检查应能指出会发现什么具体
错误，以及发现后如何处理，不为小改动建立评分表或反复验证已经确认的判断。

全文重构时做 argument audit：

- thesis 是否有直接主证据；
- 每个 design choice 是否回应明确 requirement；
- 每个主要实验是否说明它要区分什么；
- 并列项是否同层，递进是否真有依赖，因果是否有足够设计；
- control 是否靠近被排除的 alternative；
- boundary 是否可见；
- 主结果是否被实现细节淹没；
- 各 section 是否形成不同的 exit belief。

文件修改先对照 diff 核对受保护内容；涉及较多公式、数值或 claim 时，可用 invariant checker 辅助：

```bash
python3 scripts/verify_invariants.py source.tex revised.tex
```

退出码 1 表示锁定 span 不一致；退出码 2 表示语义风险标记变化或脚本警告，均需人工核对。
已批准的公式表述、否定或引用修正可能触发报警，核对依据后记录为有意变化，不为清零反复运行，
也不把人工认可称为自动通过。退出码 0 不证明语义等价。若有 `$` 配平或可疑数学 span 警告，
先修复解析问题再比较。LaTeX 文件修改后编译，确认引用、公式与表图有效。

invariant 检查只验证”不许变的内容幸存”，最后还要对修订稿做输出端复检，确认该改的确实改了：

- 在修改范围内检查原问题是否解决、是否引入术语漂移或新的重复；句架、标点和中文 pattern
  的频次仅定位候选，不设配额、不要求清零，只报告有具体阅读或论证问题的残留；
- 一致性核对清单：派生数字（倍数、百分比、差值、占比）可由其原始量复算；图注表注与正文
  数字一致；交叉引用（章节号、图号、表号、方程号）存在且指向正确；移动后的 citation 仍贴在
  原命题上；
- 改动涉及图像内容或 panel 描述时，核对当前图像中的实验对应、位置、单位和误差棒定义；
  编译成功不证明这些一致。未能查看图像时，报告图像相关核对未完成，继续独立的文字修改；
- 无法在 `locked` 下解决的异常列为 `uncertain` 交作者，不得靠改写掩盖。

## Evidence-calibrated 前置材料

局部校准只需明确的原文、问题、证据锚点和用户授权，内部简记修改前后命题及依据；不得借此
推断全文 thesis 或改写其他主张。全文级校准再结合 thesis、主要正反证据、不能动的内容和 venue
约束，按 [advocacy-voice.md](references/advocacy-voice.md) 记录。已有材料足够就直接使用，
不要求作者重新填写；证据不足只停止受影响的修正，不扩展任务。

## 输出契约

- **rewrite/edit**：干净稿不带模式标签、评分、argument graph、ledger 或编辑前言。局部修改简述
  改了什么、保留什么及验证结果即可；全文修改再说明结构判断（包括无需重排）和主要改动范围。
  有未解决的 claim–evidence mismatch、`uncertain` 或核对异常必须报告。操作计数、reverse outline、
  target outline 和完整 change log 仅在用户要求或确实有助解释改动时提供。
- **detect/assessment**：先给真实的质量判断；没有具体缺陷就明确建议保留，不凑 findings 或替代稿。
  有问题时给精确原文、理由和修改建议；全文先报告论证与结构问题，再报告词句问题。评估不自动编辑。
- 只报告核实过的计数，不输出 AI 概率或 detector 分数。
- 未解决的 claim–evidence mismatch 必须出现在报告中，不能靠改写抹掉，也不得借"默认只给干净稿"
  省略。
- `review-aware` 编辑简述主要优化的证据比较、novelty 或 scope 表达；未做实际评分就不宣称
  提分。若用户要求评分比较，报告所用 reviewer、协议和实际变化，不把 AI 分数称为科学质量验证。

## Stop conditions

停止受影响的改动，但继续其他可安全完成的部分：

- 输入不足以判断是完整稿，却要求全文 thesis；
- 两个有充分支持、但会导向不同科学结论的 thesis 无法仲裁；
- 修改需要原稿中不存在的事实、引用、比较、机制或实验；
- citation scope、artifact identity、control 所针对的 alternative 或关键术语无法确认；
- 用户要求制造错误、刻意口语化或以绕过 AI 检测器为目标。

绝不编造细节、个人经历、引用、数据、机制、baseline、限制或实验条件；绝不为了“像人”改变合理
读者对证据的理解。完整稿重构的目标是恢复已有科学论证，不是替作者发明另一篇论文。
