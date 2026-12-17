# 改写规则与分节指引

同一个原句，安全编辑与改变科学含义的界线取决于已有证据和授权。先看三个构造例：

| 原句 | `locked` 安全改法 | 需要什么才可再具体一步 | 无依据时的错误改法 |
|---|---|---|---|
| It is worth noting that the method takes 38 ms per example on one A100 GPU. | The method takes 38 ms per example on one A100 GPU. | 计时协议明示测量的是推理，且允许补该信息 | Inference takes 38 ms per example on one A100 GPU. |
| This elegant sharing design removes 12M parameters without reducing accuracy. | This sharing design removes 12M parameters without reducing accuracy. | 方法定义确认共享对象确实是投影矩阵 | Sharing the projection matrix removes 12M parameters without reducing accuracy. |
| Several limitations remain: all data are in English and the retriever is fixed. | Limitations include English-only data and a fixed retriever. | 协议明确在哪一阶段固定，并核实是否还有其他阶段 | The retriever remains fixed during fine-tuning. |

有锚点不等于有权限。澄清同一对象可沿用作者定义；搬移证据要有结构授权；
改变命题、范围、强度、比较含义或新颖性需要 `evidence-calibrated`。不能用例句补事实。

## 导航

- 局部改写规则；读者前提；冲突仲裁；否定分类
- 实验细节路由；分节指引；与其他 skill 的边界

## 局部改写规则

| # | 规则 | Before | After |
|---|---|---|---|
| 1 | 删无命题导语 | “It is important to note that the model retains 78.6% accuracy under 20% label noise.” | “The model retains 78.6% accuracy under 20% label noise.” |
| 2 | 让已有数字承担评价 | “Training takes just 38 ms per example on one A100 GPU.” | “Training takes 38 ms per example on one A100 GPU.”（just 仅为语气词时） |
| 3 | 命名模糊对象 | “This issue, the memory cost of the KV cache, limits applicability beyond 64k tokens.” | “The memory cost of the KV cache limits applicability beyond 64k tokens.” |
| 4 | 用动作动词 | “We perform an analysis of representation similarity with centered kernel alignment.” | “We measure representation similarity with centered kernel alignment.” |
| 5 | 处理虚假对立 | “The 31% latency reduction is not merely an efficiency improvement but a new paradigm.” | 若 `new paradigm` 经确认只是无载荷评价，可保留可验证的 31% 结果；若它是 impact/novelty claim，`locked` 保留并交 audit |
| 6 | 保留真实对立 | “Retrieval reduces memory use but introduces stale evidence.” | 保留；两端都是具体技术命题 |
| 7 | 减少自动连接词 | “Furthermore, accuracy rises by 1.6 points. Moreover, latency falls by 18%.” | “Accuracy rises by 1.6 points, while latency falls by 18%.” |
| 8 | 去同层重复，不改证据来源 | “The model may possibly improve accuracy.” | “The model may improve accuracy.”；若原文另有 “our results suggest”，保留结果与推断关系 |
| 9 | 保留认识边界 | “The observational routing pattern suggests that experts specialize by domain.” | 原句清楚，保留观察性质、对象与 suggests |
| 10 | 让 claim 做主语 | “Figure 3 shows that retrieval improves exact match on all four long-context datasets.” | “Retrieval improves exact match on all four long-context datasets (Fig. 3).” |
| 11 | 删装饰，保留属性 | “This elegant sharing design removes 12M parameters without reducing accuracy.” | “This sharing design removes 12M parameters without reducing accuracy.” |
| 12 | 稳定术语 | `memory bank / retrieval repository / contextual store` 指同一已确认对象 | 统一为首次定义的 `memory bank` |
| 13 | 减少跨节复述 | 三节逐字重复同一模块清单 | 保留全部 claim，但让 Abstract 报机制、Intro 讲判断、Conclusion 讲边界 |
| 14 | 让段首服从功能 | 连续段落都以 “To evaluate…” 开头 | 在不改段落顺序时，让观察段先报观察、协议段再报操作 |
| 15 | 停在真实落点 | “The gain is confined to multi-hop questions. Taken together, this shows broad potential.” | 若 `broad potential` 只是无对象元评价且非作者 impact claim，可停在第一句；否则 `locked` 保留并交 audit |
| 16 | 具体写 limitation | “One limitation is the fact that the retriever is fixed.” | “One limitation is that the retriever is fixed.” |
| 17 | Results 标题写发现 | “Effectiveness of the Proposed Method” | “Retrieval offsets the long-context accuracy drop”——仅当本节结果确实如此 |
| 18 | Methods 去营销 | “Our powerful optimizer uses AdamW for 100 epochs at a peak LR of 1e-4.” | “We optimize with AdamW for 100 epochs at a peak learning rate of 1e-4.” |
| 19 | 引用贴合命题 | “Self-attention connects all token pairs and has quadratic activation memory [1–4].” | “Self-attention connects all token pairs [1], while its activation memory grows quadratically [2–4].”——仅当引用归属已核实 |
| 20 | 不补缺失内容 | 原稿未说明 seed 数 | 不添加；detect 中标 `uncertain`，必要时交内容审计 |

`novel`、`robust`、`significant`、`substantial`、`multifaceted`、`transformative` 和
`generalizes` 可能是科学 claim。节选里无法判断时不要删除，detect 标 `uncertain`。只有明确
属于无载荷评价且不改变 novelty、统计或 scope claim 时才改。

### Local 中禁止的“顺口强化”

| 原文 | 看似自然但禁止 | 原因 |
|---|---|---|
| `has emerged as a transformative paradigm` | `has transformed the field` | 从评价/分类变成实际影响 |
| `limited in its ability to generalize` | `generalizes poorly` | 从能力受限变成观测到差表现 |
| `may achieve 82.4%` | `achieves 82.4%` | 删除 modality |
| `within 0.5 points of` | `matches` | 引入等价判断 |
| `higher mean across tasks` | `consistently better` | 改变聚合口径和稳定性 |

局部修改可以为清晰度拆句或合句、澄清已知指代、消除冗余，但不能因此改变命题。没有问题的句子保留。
充分的局部证据与明确纠错授权允许 `local + evidence-calibrated`，但只限指定命题。

## 读者前提

按用户说明、目标 venue 和稿件定位判断读者。专业读者可直接使用的术语，不因“通俗化”而
扩写成背景课；跨学科读者尚不知道的项目术语，也不能用流畅句法掩盖。没有明确读者信息时，
沿用稿件定位，只修复能定位的理解障碍。

- 不常见术语和缩写在首次需要时给出足够定义；定义取自原稿或已核实材料，不能猜展开式。
- 先交代对象再用简称。区分独立抽样的单位、实际观测到的量和推断的目标。近义术语若各有角色，
  按角色稳定使用，避免为了统一词形丢掉区别。
- `this/these/it` 有多个合理先行词时，按原文依据点明对象；无法确定则标记，不替作者猜。
- 连续名词或修饰语掩盖“谁对谁做什么”时，展开已有关系；不添新机制或因果桥。
- Abstract 应能独立理解核心问题和结果；图注的独立可读性按
  [figure-text-consistency.md](figure-text-consistency.md) 处理。独立可读不要求重复完整 Methods。

局部修改只补理解该句段所需的最短前提；需要跨段移动时仍服从结构权限。术语精度、比较条件和
正式名称不因读者范围变广而丢失。

## 冲突仲裁

1. **hedge 与证据**：`locked` 保持 modality；只有 `evidence-calibrated` 且 evidence pack 直接支持时才校准。
2. **假对立与真实对立**：否定对象由文献、上文或真实误解提出时保留；无人提出的靶子才删。
3. **避免重复与术语一致**：只变化非术语表达；不要把 `loss`、`objective`、`regularizer` 合并。
4. **直接与学科惯例**：Methods 中必要被动、长句和名词化可以保留。
5. **段落任务与形状**：保证一段承担清楚任务，不强制每段使用同一微模板。
6. **模式权限**：`local` 不重排段落；`reconstructive` 可依据完整稿跨段、跨节重建。呈现型 evidence framing 可按结构授权执行；改变 claim 强度、novelty、scope 或比较含义的解释型 framing 需要 `evidence-calibrated`。

## 否定的分类处理

不要按 `not` 机械删除。区分限定内容是否必要与其放置方式是否合适：防止真实误读的内容保留；
独立成段打断论证时，可在授权范围内并入它所限定的主张。定理条件和实验协议中的具体解释不能
因别处提过边界就删掉；已有解释之后重复“这不证明普遍优越性”的总结才可压缩。删除不得损失
scope、依赖、比较或核心 absence。是否需要修改由信息增量和阅读作用决定，不按否定句频次决定。

| 类别 | 例子 | 处理 |
|---|---|---|
| 无支撑防御 | “This is not a trivial extension.” | 若只是无载荷防御可删；若承载 novelty/comparison claim，`locked` 保留并交 audit，不能自行补差异 |
| 虚假深刻感 | “not merely a tool, but a new way of thinking” | 若 `new way` 只是无对象修辞可删；若承载 impact/novelty proposition，`locked` 保留并交 audit |
| 正面 scope | “We do not claim to solve reasoning in general.” | 仅在原文已有具体 scope 时正面化；否则保留并标记 |
| 核心 absence | “does not require task-specific labels” | 保留“不需要”；不等于实验中一定“未使用” |
| 真实 prior 对比 | “Unlike prior methods, …” | 保留，并核实引用和比较对象 |
| 安全/因果边界 | “We do not use test examples for checkpoint selection.” | 保留否定；只有原稿明确给出验证集选择规则才可同时写出 |

## 实验细节路由

正文保留解释结论、判断公平性和理解核心方法所需的信息；附录保留复现所需但不改变主结论的
完整配方。`reconstructive` 可依据原稿已有锚点移动内容、突出已有比较；改变 claim 或证据解释
仍需 `evidence-calibrated`。任何路由都服从 materiality，不能下沉改变 headline 的证据。

| 细节 | 默认位置 | 必须进正文的情况 |
|---|---|---|
| 精确 seed 值 | 附录 | 极少 |
| 独立 run 次数、误差棒 | 正文或表注 | 通常必须 |
| workers、prefetch、logging | 复现说明 | throughput 是 claim |
| 软件版本 | 复现说明 | 影响 kernel、数值或兼容性 |
| optimizer、batch size、steps | Methods | 通常必须 |
| 完整 LR grid/schedule | 附录 | 本身是核心变量 |
| checkpoint 选择规则 | 正文 | 必须 |
| hyperparameter grid | 附录 | 正文说明预算和公平性 |
| 硬件型号与数量 | 正文或附录 | efficiency、cost、scaling claim 时必须正文 |
| hostname、job ID、绝对路径 | 不进论文 | 永不 |
| train/val/test split 原则 | 正文 | 必须 |
| metric 与统计检验 | 正文 | 指标有歧义或为新指标时必须 |

改变定理范围的假设、检验主要替代解释的控制实验及影响主结论理解的边界（M2–M3）不能藏入附录。

## 分节指引

有投稿或篇幅要求时，先核对适用版本的模板或官方说明，分清硬性限制、推荐写法和作者偏好。
例如摘要的段落数与建议句数可能具有不同约束力。不要把某篇论文的页数或句数沿用到其他稿件。

以下按章节功能给出建议。完整稿先判断结构是否健全，有结构缺陷且获授权时
再按 [manuscript-reconstruction.md](manuscript-reconstruction.md) 重建。局部编辑只看对应功能和
直接依赖，不要求全文 thesis、argument graph 或 target outline。

### Abstract

- 单读第一句，读者能否说出研究对象和要解决的问题？可以直陈任务或提出具体问题。若必须读到
  第三句才知道前两句为什么存在，先把它们所服务的问题提出来。
- 以前人已知结果引出尚未解决的问题。若一个条件只限定下句结论，把两者放在一起。用具体动词
  说明本文提出、证明或测量了什么，让读者在方法出现时就看出它如何回应问题。
- 理论稿给出主结论、决定其范围的假设，以及使结果成立的关键直觉。区分定理保证、直觉解释和
  实验观察。机制解释要能接回刚才的结论，不能用下一项贡献打断推理。
- 过长时先排信息主次。全文有据且获准调整时，将并列的次级速率、设置清单或逐项比较留给正文，
  核实原文仍有落点。保留改变主结论理解的限制、关键对照和不利结果。压缩后再单读摘要。

### Introduction

- 开头让读者多知道一件事，例如问题来自哪项预测、哪种比较，或为什么已有界不能回答它。
  检查摘要与首段、首段与次段是否重复铺垫。
- 引出本文做法之前，先交代直接前序工作已经解决了什么，在哪些假设下有效，还留下什么问题。
  其余相邻方向可放进独立的 Related Work 段落或章节。让引用紧跟其支持的判断，避免重复综述。
- 用遗留问题引出关键选择和主要发现。若贡献列表便于区分独立结果，放在读者理解这些结果之后，
  避免把同一工作按提出、实现、评估拆成三项。

### Method

- Method overview 按概念依赖和科学角色组织：为什么需要 → 承担什么功能 → 如何实现。
- Algorithm、training、sampling、measurement 或 execution protocol 子节才按输入、转换、输出或
  时间顺序写；不要按代码调用图、项目开发历史或 job 提交顺序组织整个 Methods。
- 每个主要组件先说明它满足哪个 requirement，再写形式和接口。既不影响核心机制、结果解释、
  公平比较或复现的实现细节进入 SI 或删除。
- 优先可复现，保留必要被动、公式、术语重复和完整 protocol；删除没有方法学含义的营销评价。

### Results

- 理论转实验时，点出定理仍未决定的实际问题或可检验的推论。下一段说明改变哪个量、固定什么，
  为什么这个比较能帮助判断。有限样本的排序与渐近保证分开写，模拟结果不能代替证明。
- 用实验目的或有证据的发现组织标题和段落。内部代号、数据集或构造名称放在读者明白比较目的之后。
  多个对照相继出现时，说明上一项比较还混合了哪些影响，以及下一项控制了什么。
- 按读者验证 thesis 所需的依赖顺序组织，而不是按实验执行时间线。常见顺序是主结果 → strongest
  comparator → 主要替代解释/control → mechanism/ablation → boundary，但应服从论文类型。
- 每个主要结果单元应完成四种功能：为什么需要这个判断、做了什么选择、观察到什么、它改变了
  什么认识。功能可以分布在多个段落，不能机械套成四句微模板。
- 失败结果若推动下一轮实验，应写清上一结果留下的问题和下一选择如何响应，形成真实递进，而不是
  用 `next/furthermore` 记录时间线。
- 先写观察或 claim，再给 figure/table；保留 comparator、单位、条件、聚合口径和已有 uncertainty。
- 不添加未经实验支持的机制解释。主科学证据、方法价值证据、control 和工程可靠性测试不等权。
- 按 materiality 保留负面异质性和 boundary，不因其技术性或不利而藏入附录。

### Proofs / Appendix

- 关键推导前交代当前要界定的量及原因。上下界用到同一约束时，解释它在两边各起什么作用。
  引入反例前交代它检验哪条假设。正文重组后按新顺序核对附录的术语、假设、图表和回指。
- 不以压缩为默认目标。分类讨论、符号核对、局部条件重述和实现细节，只要服务推导或复现就保留。
- 优先修复逻辑跳步、对象混淆、错误回指和实际不存在的例外，不追求正文式叙事节奏。
- 正文 proof sketch 可概括路线；附录完整证明不因其细节已被概括就删减。关键定理条件仍须在
  正文陈述清楚，不能用路由细节的理由隐藏边界。
- 指标相近不等于预测分布相同；总体单射性不保证跨种子优化稳定。只修正原句实际混淆的层次，
  不在每段后补同一免责声明。

### Discussion

- 第一段回答 thesis 和跨实验共同建立的认识，不复述方法流程、组件清单或 Abstract。
- 区分直接观察、支持的解释、因果结论和展望四种强度；让解释服从 evidence type。
- 说明不同 use case、baseline 或 control 共同支持什么、在哪些条件下不同。
- 把 limitation 绑定到受影响的具体 claim 和适用边界，不写道歉模板，也不做积极包装。

## 与其他 skill 的边界

- 本 skill 不替代结果、证明或引用审计。现有证据足以支持且用户已授权的局部纠错可直接完成，
  不要求另起审计；无法确认的事实保留并报告，不用润色掩盖。
- 需要额外调查时可建议 `paper-claim-audit` / `experiment-audit`、`citation-audit` 或
  `kill-argument`；不因一个局部问题自动扩展任务或启动整套流程。
