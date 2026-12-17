# 全文科学论证重建

这是 Deep 路径的工具箱，不是每篇稿件都要完成的表单。按问题选择：
- 研究问题有争议，先看第 4 节；动机或实验关系断裂，看第 5–6 节。
- 主结果被淹没或细节放错位置，看第 7–9 节；跨节移动多、遗漏风险高时，再用第 2–3、10 节追踪来源。
- 重构后按第 12 节复检受影响的关系。评估任务只诊断，结构健全时保留，不为建立提纲而改稿。

结构重建可以改变 presentation policy，不能突破 evidence set 和 entailment envelope。原稿中的
连接词、组件顺序和实验时间线不是锁定内容；数字、命题、scope、modality、比较口径、引用归属和
证据上限仍然锁定。

## 1. 先识别论文类型

论文可以包含多种元素，但先确定主要 reader-belief path。不要把所有稿件强迫成同一模板。

| 主要类型 | 核心 reader question | 常见论证路径 |
|---|---|---|
| **科学发现型** | 观察到了什么，怎样知道，可能由什么解释？ | 现象 → 关键证据 → 替代解释/control → 机制或边界 |
| **算法/方法型** | 现有方法缺什么能力，本文哪个选择补上了它？ | 障碍 → 设计要求 → 核心方法 → 主 benchmark → control/ablation → 边界 |
| **科学工作流/Agent 型** | 专家决策或工具链的哪一环限制了科学任务，系统如何改变它？ | 真实任务困难 → 决策瓶颈 → 设计原则 → 科学 use case → 自适应价值 → 执行可靠性 |
| **数据集/资源型** | 缺少什么资源，新的覆盖或质量如何改变研究能力？ | 数据缺口 → 构建原则 → 覆盖/质量 → 下游验证 → 使用边界 |
| **科学应用型** | 新方法怎样帮助回答一个领域问题？ | 科学问题 → 现有工具不足 → 方法适配 → 领域结果 → 科学解释/限制 |
| **理论型** | 已有结论留下了什么问题，哪些条件使新结论成立？ | 问题与前序工作 → 假设与目标 → 主结论及直觉 → 关键论证与边界 → 如有实验，说明它检验的推论或定理未回答的问题 |
| **观察性型** | 数据支持哪种解释，哪些混杂仍存在？ | 观察 → 竞争解释 → sensitivity/negative control → bounded interpretation |

类型决定证据的组织方式，不决定固定 section 数量。工作流论文不必有两个案例，方法论文也不必
总是以 ablation 结尾。若稿件同时是方法型和科学应用型，选择能够解释 headline evidence 的主
路径，另一类型作为次级证据功能。

## 2. Content inventory：先盘点，不润色

跨节拆并可能丢失条件或引用时，为相关段落、图表和关键句保留可回查的位置。按需选取以下字段：

```text
span ID / section / proposition / modality / scope / aggregation
citation or figure-table anchor / method decision / direct observation
comparison / alternative explanation / control / negative result / boundary
detail type / repeated elsewhere / unresolved referent
```

按实际论证选择节点类型，无需凑齐：

| 节点 | 作用 |
|---|---|
| **OBS** | 可观察的问题、失败或反常现象 |
| **KNOWN** | 原稿或引用提供的已有事实 |
| **REQ** | 由问题推出的设计要求 |
| **DEC** | 作者作出的设计选择 |
| **METHOD** | 方法、机制、协议或组件 |
| **Q** | 实验准备回答的评价问题 |
| **EV** | 直接结果或证据 |
| **ALT** | 竞争解释、混杂或可能误读 |
| **CTRL** | 针对 ALT 的 control、ablation、intervention 或证明 |
| **BND** | 边界、失败模式、反例、未验证范围 |
| **TH** | 候选 thesis 或 section-level claim |

需要编号时可用 `SRC-*` 表示原稿位置，上表前缀表示论证节点，`DET-*` 表示细节层级。
证据重要性分级 M0–M3 见 [advocacy-voice.md](advocacy-voice.md)。

“我们运行了五个模型”“模块包含三个子层”不是自动的 TH；它们通常是 METHOD、协议或实现细节。
只有当其本身构成可区分的科学结论时，才升级为 claim。

## 3. Reverse outline 只描述现状

难以判断段落顺序时，用一句话概括相关段落的当前功能，例如：

```text
P12：列出三个模块，但没有说明对应障碍。
P13：报告主结果，同时混入训练参数和两项实现验证。
P14：把两个独立结果写成 therefore 因果。
P15：真正解释研究动机，但出现得太晚。
```

重点识别：

- 一段承担问题、方法、结果、解释四个认识层级；
- 同一 claim 在 Abstract、Introduction、Results、Discussion 用相同组件清单重复；
- 解决方案先出现，真实障碍后出现；
- experiment 只有 protocol，没有要区分的判断；
- control 远离它排除的 alternative；
- negative result 被写成开发插曲，未说明它如何推动下一步；
- 实现验证与主科学案例等权；
- Results 按任务提交或实验时间排列；
- Methods 按代码调用图或开发历史排列；
- 结论只概括“系统做了什么”，没有说明建立了什么认识。

Reverse outline 不是 target outline。不要只把它压缩或换词。

## 4. Zero-shot thesis inference

### 4.0 先沿用已确认的决定

先读已有的作者决定、当前有效提纲或交接记录，再判断哪些内容仍需推断。优先级为：作者最新
明确要求和已确认取舍 → 与之相容的当前提纲 → 从稿件推断。不要因旧 synopsis 中仍有一张表，
就恢复作者后来决定合并进图的表；也不要因次要结果更亮眼，就把已经确定的问题换成邻近问题。

只沿用与本次修改相关的记录，不强制建立新文件。跨会话重构产生新的明确取舍时，可在现有
提纲或交接记录中简记决定及被替代内容；不要把模型自己的偏好记成作者批准。若当前证据反驳
已确认的 thesis，或多个有效记录冲突，指出具体冲突，按已有纠错授权处理；没有授权则只暂停
依赖该决定的改动。作者决定不使缺少证据的主张成立。

### 4.1 生成候选

对尚未确定的 thesis，从以下位置交叉提取 1–3 个候选：

- Title 的对象与 claimed change；
- Abstract 的问题、方法差异和代表性结果；
- Introduction 的具体 gap 或 failure consequence；
- Results 中证据最集中、最能改变读者认识的 finding；
- Discussion 对跨实验共同结论的解释；
- 哪项结果解释了大多数 design choice 为什么存在。

有竞争性候选时，重点比较：

```text
candidate thesis
supporting spans
contradicting or limiting spans
which design choices it explains
which major results it makes necessary
claim scope and maximum justified strength
status: resolved | competing | underdetermined
```

### 4.2 选择规则

优先选择：

1. 被主结果直接支持；
2. 能解释核心设计要求，而不是复述组件；
3. 与全文 scope 和 aggregation 一致；
4. 能说明主要 section 为什么存在；
5. 不需要原稿外事实；
6. 对反例和 boundary 仍然成立。

不要把以下内容误当 thesis：

- “我们提出一个包含 A、B、C 的框架”；
- “我们进行了大量实验”；
- 最强形容词所在句；
- 方法名加 `novel/robust/comprehensive`；
- 仅说明工具可以运行的 implementation claim。

两个候选若只是强调层级不同，采用证据覆盖更完整的版本，不为保守而削弱已有支持的主张。
只有它们会导致实质不同的科学结论、结果主次或 scope 时才询问作者。

## 5. Motivation chain：每个设计必须回答一个要求

全文核心链：

```text
可观察的科学问题或失败
→ 失败为什么重要
→ 现有指标、方法或流程为什么不足
→ 解决方案因此必须满足什么要求
→ 本文选择了什么设计
→ 哪类实验才能检验该设计
```

### 5.1 六类动机

| 层级 | 必须回答的问题 |
|---|---|
| **论文级** | 为什么这个问题值得形成一篇论文，而不只是一次实现？ |
| **方法级** | 为什么现有方法或固定协议不能直接完成目标？ |
| **组件级** | 这个组件解决哪个明确障碍或满足哪个 requirement？ |
| **实验级** | 这项实验准备区分什么判断或排除什么解释？ |
| **段落级** | 为什么这一段必须出现在上一段之后？ |
| **细节级** | 这个参数、设置或实现事实如何影响解释、公平性、scope 或复现？ |

### 5.2 合法与非法的桥

合法桥必须由原稿已有内容支持：

```text
观察 OBS：标准指标无法区分两个实际行为不同的模型。
要求 REQ：验收必须包含目标任务行为。
设计 DEC：加入目标任务评价。
```

非法桥是从组件存在反向编造问题：

```text
原稿只有一个 routing module。
重写凭常识声称“现有方法无法处理长程依赖，因此必须 routing”。
```

缺少中间桥时：

- 可用原稿已有的观察性动机；
- 可标记 missing bridge；
- 不得用 `To address this challenge` 或 `therefore` 掩盖缺口；
- 不得把一般领域背景冒充本文 design requirement。

## 6. Argument graph：先判断关系，再写过渡

对于有争议或因移动而变化的关系，核对：

```text
source node / target node / relation / anchor spans
maximum justified strength / supported | ambiguous | unsupported
```

### 6.1 关系判定

| 关系 | 判断问题 | 常见误写 |
|---|---|---|
| **并列** | A、B 是否独立回答同一上位问题？ | 因为按时间先后，误写成递进 |
| **递进** | B 是否依赖、扩展、修复或提高 A 的证明力度？ | 用 `furthermore` 把无关实验硬接起来 |
| **因果** | 是否有干预、识别设计、机制证明或形式证明？ | A 后发生 B，就写 A leads to B |
| **对比** | A、B 是否在同一维度、条件和 aggregation unit 上比较？ | 不同数据、预算或任务仍直接说 superior |
| **前提** | 不接受 A 时，B 是否无法成立或理解？ | 把 requirement 与 design 写成两个并列贡献 |
| **控制** | CTRL 是否明确改变或固定 ALT，以排除一个命名的 alternative？ | 任何附加实验都叫 control |
| **让步** | BND 是否限制但不推翻经过限定的 TH？ | 把反例放进模板 limitation，不回到 claim |
| **边界** | BND 是否改变 TH 的适用范围、稳定性、实用性或解释强度？ | 因为是负面结果就移入 SI |
| **证据支持** | EV 是否提高对 TH 的相信，但不建立因果？ | `supports` 被写成 `proves mechanism` |

### 6.2 连接词后置

关系确定后再决定是否需要显式连接词。相邻事实已能显示关系时，可以不用 `Furthermore`、
`Therefore` 或 `Taken together`。连接词不能承担原稿中不存在的逻辑。

错误：

```text
A improves accuracy. Therefore, A reduces latency.
```

如果两者独立测量，应写成并列结果。若 B 是 A 未解决问题推动的下一步，应明确指出 A 留下了什么
缺口，再写 B 如何响应，而不是只加 `next`。

## 7. Evidence typing：不要把所有实验等权

### 7.1 证据类型与上限

| 类型 | 通常可以支持 | 通常不能自动支持 |
|---|---|---|
| 定义/协议 | 做了什么、输入输出和条件 | 方法有效或优于 baseline |
| 直接观察 | 指定条件下的结果 | 机制、因果或广泛泛化 |
| 明确比较 | 指定 comparator、条件和 aggregation 下的差异 | 未测试任务上的 superiority |
| 重复/稳健性 | 已测试 seeds、数据或条件内的稳定性 | 任意分布外泛化 |
| Ablation | 移除组件后在该配置中观察到的变化 | 普遍必要性或唯一机制解释 |
| Control | 在设计与结果允许时，削弱或排除特定替代解释 | 排除所有可能解释 |
| Intervention/识别设计 | 设计有效时的因果关系 | 超出干预范围的机制 |
| 定理/证明 | 假设范围内的形式结论 | 未被证明的优化、有限样本恢复或假设外表现 |
| Negative result/counterexample | 限制 scope，或直接反驳强 claim | 可忽略的“工程细节” |

指标结果、分布性质、总体定理和训练行为是不同命题。例如评分值相同不表示两个参数都达到
总体最优；一个样本量上的加倍训练预算也不能确定整条最终收敛曲线。假设外的正向观察仍应按
实际条件报告，不能因无理论保证就删去其科学价值，也不能把它当作定理的外推证明。

### 7.2 论证层级

| 层级 | 功能 | 常见位置 |
|---|---|---|
| **主科学证据** | 直接回答 headline scientific question 或主要 use case | Abstract、主 Results、Discussion |
| **方法价值证据** | 说明核心设计相对 fixed protocol、baseline 或替代策略增加了什么 | 主 Results |
| **机制/control 证据** | 解释结果或排除主要替代解释 | 紧邻主结果 |
| **工程可靠性证据** | 验证实现、接口、约束、后端或运行确定性 | Methods、专门验证节或 SI |
| **复现细节** | 让他人重复计算，但不改变主结论 | Methods/SI |
| **运行残留** | job ID、绝对路径、内部版本史、调试过程 | 不进入论文 |

一项 experiment 的层级由它对 thesis 的作用决定，不由它执行得早、规模大、名字叫 ablation/control
或作者投入很多时间决定。

## 8. Section contracts：每节改变读者的哪种认识

章节分工不清时，针对受影响的节考虑：

```text
reader question
entry knowledge
required argument nodes
exit belief
details allowed here
details routed elsewhere
```

`entry knowledge` 指目标读者已有的知识，不等于作者熟悉的项目背景。依据用户、venue 和稿件
定位判断读者；局部任务只修影响当前句段理解的缺口。首次用到的不常见术语需有足够定义，
模糊指代需能回到唯一对象，解释桥需有原稿依据。具体规则见 `rewrite-rules.md` 的“读者前提”。

### Abstract

- **Reader question**：什么具体矛盾需要解决，本文改变了什么，主要证据是什么？
- 先给科学问题或关键失败，不先列组件。
- 给核心设计原则，不给完整模块目录。
- 选择能代表 thesis 的结果，不平均概括所有测试。
- 关键 M3 boundary 紧邻 headline；不要写泛化 limitation 清单。

### Introduction

- **Reader question**：为什么现有知识或流程不足，因此方法必须满足什么要求？
- 使用完整 motivation chain：问题 → 后果 → precise obstacle → prior insufficiency → requirement →
  design choice → evaluation question。
- Related work 按能力和未满足 requirement 组织，不按引用逐篇罗列。
- 贡献列表不能替代设计推导。

### Methods

- **Reader question**：方法如何满足前面推出的 requirement，怎样复现？
- Method overview 按概念和科学依赖组织：为什么需要 → 承担什么角色 → 如何实现。
- Algorithm、training、sampling、measurement 或 execution protocol 子节可以按时间顺序。
- 不按代码调用图、开发历史或内部目录组织整个 Methods。
- 核心抽象先于实现配方，完整低层配置路由到 SI。

### Results

- **Reader question**：哪些证据使读者接受、修正或限制 thesis？
- 默认依赖顺序：headline result → strongest comparator → main alternative/control → mechanism/ablation
  → boundary；根据论文类型调整。
- 每个主要结果单元完成：为什么要做这个判断、选择了什么、观察到什么、它改变了什么认识。
  这些功能可跨多个段落，不能机械套成四句模板。
- 失败结果若推动下一步决策，应写成递进证据，不是开发日志。

### Discussion

- **Reader question**：跨实验共同建立了什么认识，哪些是观察、解释和边界？
- 第一段回答 thesis，不复述工作流或模块清单。
- 综合不同实验之间的共同点与差异。
- 将解释强度限制在 evidence type 内。
- Limitation 绑定到受影响的具体 claim，不使用道歉模板。

### Conclusion

- 总结已经建立的认识、适用范围和意义。
- 不重复 Abstract 的组件列表或 Results 的数字目录。
- 没有新证据时不升级领域影响。

### Supplementary Information

- 放置完整证明、复现配方、低层异质性和实现覆盖；不以压缩为默认目标。
- 分类讨论、符号核对、局部条件重述服务推导时保留，不因正文已有 proof sketch 就删减。
- 关键定理条件、主要 control、M2–M3 boundary 和反驳 headline 的结果不能只藏在 SI。

## 9. 技术细节路由

对每项细节依次问：

1. 是否解释一个关键 design choice？
2. 是否改变结果解释或 claim scope？
3. 是否决定比较公平性或 aggregation？
4. 是否排除主要替代解释？
5. 是否为理解核心方法不可缺？
6. 是否只为复现服务？
7. 是否只是运行历史或内部 artifact？

建议层级：

| 层级 | 定义 | 路由 |
|---|---|---|
| **DET-0** | 一句话理解方法不可缺的机制或原则 | Abstract/Intro/Method overview |
| **DET-1** | Claim-critical design choice、比较条件、关键 measurement | Methods 主文或 Results 对应位置 |
| **DET-2** | 超参、完整协议、版本和复现配方 | Methods detail/SI |
| **DET-3** | Job ID、内部代号、绝对路径、调试和开发历史 | 删除或仅在内部 artifact ledger |

Scientific control 回答“效应是否由目标机制/解释产生”，通常属于 Results。Implementation
validation 只回答“工具、接口、guard 或后端是否按设计运行”，通常属于 Methods、专门可靠性节或
SI。不要把所有名为 control/ablation 的实验统一放在 Results，也不要因为结果负面就把它降为细节。

## 10. 从 argument graph 生成 target outline

Target outline 应由 reader-belief dependency 导出，而不是把 reverse outline 缩短。

建议顺序：

1. 读者必须先接受的具体问题；
2. 该问题推出的 design requirement；
3. 方法最关键的结构选择；
4. 最直接回答 thesis 的证据；
5. 排除主要替代解释的 control；
6. 解释结果的机制或消融；
7. 限制适用范围的 boundary。

涉及多处拆并时，可用以下映射防止遗漏条件和引用：

```text
source span
current role/location
target role/location
operation: keep | move | split | merge | compress | route-to-SI
relation before / relation after
reason and anchor
affected citation / figure / table
```

允许的 source-grounded 操作：

- 把晚出现的真实问题前置；
- 把 requirement 与响应它的 design choice 相邻放置；
- 将多功能段落拆开；
- 合并跨节重复 claim，并让各节承担不同功能；
- 把 control 移到它排除的 alternative 附近；
- 将实现验证路由到 Methods/SI；
- 将推动下一步的 failure 写成递进关系；
- 当因果只来自错误的 discourse marker、不是独立 content claim 时，将表面因果改为并列、支持或
  中性观察；若因果本身是原稿 claim，则保留并交 claim–evidence audit。

禁止的操作：

- 从设计存在反向发明领域 gap；
- 把相关性升级为因果；
- 生成原稿没有的机制或 baseline；
- 用“更聚焦”为由隐藏改变 headline 的 adverse evidence；
- 移动引用后让其看似支持更宽命题。

## 11. 结构 pass 与语言 pass 分开

先确认结构缺陷；没有缺陷则 target outline 等同现状，跳过结构 pass。已确认的良好结构不因
进入语言 pass 而重新讨论。

### 结构 pass

只处理：

- thesis、motivation chain 和 section contracts；
- move、split、merge、compress、detail routing；
- argument relation 和 paragraph function；
- 主次、climax、control 和 boundary 的位置；
- 有 source anchor 的动机桥和解释桥。

不要在此阶段花时间替换 `utilize`、随机变化句长或清理所有连接词。

### 语言 pass

Target outline 稳定后，才执行：

- 删除无命题元话语；
- 让数字和具体对象承担评价；
- 稳定 canonical terms；
- 调整句长以服从信息负载；
- 减少重复段首和虚假综合；
- 对齐子领域社区语域。

语言 pass 不能重新改变已经确认的 argument graph。

## 12. 全文自检

以下用于全文重构。局部修改只检查受影响的命题及直接依赖，按 `SKILL.md` 的比例原则执行，
不为一个句子的修正重新填写全文框架。

### Thesis 与动机

- 删除方法名和组件名后，论文是否仍提出清楚的科学问题？
- Thesis 是否由主结果直接支持，而不是由系统完整性支持？
- 每个核心 design choice 是否回应明确 requirement？
- 每项主要实验是否说明要区分什么判断？

### 关系

- 每个 `because/therefore/leads to` 是否有足够证据？
- 并列项是否真在同一层级？
- 所谓递进是否由上一结果留下的问题推动？
- 对比是否共享条件、维度和 aggregation unit？
- Control 是否明确针对一个 alternative？
- Boundary 是否回到受影响的 claim？

### 证据层级

- 主科学案例是否被实现验证抢走篇幅？
- 方法价值实验是否被误写成第三个平行 use case？
- 工程可靠性证据是否被误当科学结论？
- Negative result 是否因其不利而被下沉？
- 复现细节是否淹没 reader-belief path？

### Section contracts

- Abstract 是否先给问题和主要证据，而不是组件目录？
- Introduction 是否从 obstacle 推出 requirement？
- Methods overview 是否按概念依赖，而不是代码执行顺序？
- Results 是否按验证 thesis 的顺序？
- Discussion 是否回答跨实验共同认识，而不是复述全文？

### Stop conditions

以下情况只停止受影响的重构：

- 两个 thesis 均有充分支持且会改变科学结论；
- motivation chain 的关键箭头在原稿和引用中均无锚点；
- control 所针对的 alternative 无法确定；
- citation、figure 或 artifact 身份无法追踪；
- 结果与 Abstract headline 直接冲突，但 scope 无法仲裁；
- 输入缺少核心 section，不足以支持全文判断。

不要用流畅句子掩盖这些不确定性。可以继续完成不依赖争议节点的部分。
