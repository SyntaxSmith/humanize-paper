# AI 味信号清单(八层)

用来**识别**,不是用来机械匹配。每条的判断标准都是同一个:删掉这个词/句/结构,读者
少知道了什么?如果"什么也没少",才是问题。未标来源的 before→after 均为构造例,只说明
改写方向,**不主张某句必然由 AI 写**。

**权限栅栏**：catalog 里的 after 不是自动替换规则。`locked` 下必须保留原稿的 modality、scope、
因果/相关、比较口径、novelty 和 impact proposition；显式 content claim 即使证据可疑也应保留并
交 audit。只有未承载独立 claim 的 discourse marker 才能作为关系修复删除。任何从
`may/suggests/is associated with` 到 `shows/causes` 的变化都只限 `evidence-calibrated`。

一个孤立的词或句式不算 finding;同一 span 里多个弱信号叠加,算**一个** finding。

## 导航

- 0：完整稿的科学动机与论证关系，manuscript 优先检查
- 1–2：词汇与句法，结构稳定后再检查
- 3–4：段落结构与修辞
- 5–6：内容证据与全文分布
- 7–8：社区惯例与作者投入
- 中文稿件：1–4 层的中文 pattern 对照见 [community-lexicon.md](community-lexicon.md) 第 5 节

完整 manuscript 不从高频词、句长或连接词开始。先判断论文是否说明了“为什么做”，以及不同
内容究竟是并列、递进、因果、对比、前提、控制还是边界。表面语言问题只在 target outline 和
argument graph 稳定后处理。

> **关于"文字很无聊"**:无聊通常不是独立的病,而是前几层叠加后的可观察结果——每个
> 具体数字被换成评价词、每个取舍被抹平、每个句子长度趋同、每段都同构。不要直接去"让它
> 更生动"(那会诱导加装饰性比喻,更假)。先修复科学动机、论证层级和证据关系，再处理修辞、
> 分布和模板化，信息密度和节奏会随之恢复。

---

## 0. 全文科学动机与论证关系

这一层只用于完整 manuscript，并优先于词汇和句法。核心问题不是“像不像 AI”，而是原稿是否
按照科学推理组织，还是按照组件目录、项目开发史和实验执行时间堆砌。

| 信号 | 技术报告式表现 | 需要重建的关系 |
|---|---|---|
| **方法无动机** | 先列模块、算法或 guard，后文才补问题 | obstacle → design requirement → choice |
| **实验无问题** | 直接写运行设置和结果，不说明准备区分什么判断 | evaluation question → experiment → evidence |
| **结果无解释** | 段落停在数字和图号，读者不知道它改变了什么认识 | observation → supported claim/boundary |
| **并列/递进混乱** | 按时间发生的 A、B 被写成递进；真正依赖的两步却列成平行模块 | 判定 B 是否依赖、扩展或修复 A |
| **伪因果** | 用 `therefore` 把两个各自独立的命题表面连接 | 若因果不构成独立 claim，可修复为中性关系；显式因果 claim 在 `locked` 下保留并交 audit |
| **Control 失位** | Control 远离它排除的 alternative，或与 use case 等权平铺 | alternative → control → bounded conclusion |
| **系统中心化** | 系统、框架和模块成为主要主语，科学问题退居背景 | 科学问题建立必要性，系统作为响应出现 |
| **证据等权** | 主科学案例、方法比较、实现验证和复现测试篇幅相近 | headline evidence > method value > engineering validation |
| **执行时间线** | Methods/Results 按 first/then/next/finally 或 job 顺序展开 | 按概念依赖和 reader-belief path 重排 |
| **细节无角色** | 参数、接口、文件和脚本大量出现，却不影响解释、公平性或复现 | DET-0/DET-1 主文，DET-2 Methods/SI，DET-3 删除 |
| **负面结果变日志** | 失败只被记录为“随后重试”，没有推动下一选择 | failure → unresolved issue → next decision |
| **结论复述组件** | Discussion/Conclusion 再列一次系统做了什么 | 综合跨实验建立的认识和适用边界 |

诊断时为每个 major section 写出 `reader question` 和 `exit belief`。若无法说明一段为什么必须在
上一段之后，不能用连接词强行拼接；回到
[manuscript-reconstruction.md](manuscript-reconstruction.md) 建 motivation chain 和 argument graph。

---

## 1. 词汇层

| 信号 | AI 式 | 更像研究者 |
|---|---|---|
| 空泛时代背景 | "In recent years, large language models have emerged as a transformative paradigm across a wide range of domains." | "Autoregressive language models can solve some tasks from in-context examples, but their planning accuracy drops as the horizon grows." |
| 无证据评价词 | "Our novel and robust framework achieves remarkable and comprehensive improvements." | "The method improves mean accuracy on 7 of 8 datasets, with an average gain of 1.8 points." |
| 模糊代词+抽象名词 | "This approach effectively addresses this critical challenge." | "The retrieval cache reduces repeated encoder calls during autoregressive decoding." |
| 轻动词+名词化 | "We conduct an evaluation of the robustness of the model." | "We evaluate robustness under label noise and distribution shift." |
| 术语同义漂移 | "our framework / architecture / paradigm / system" 交替指同一对象 | 正式命名后统一 "the model" 或方法名;只在确有层级差异时用 architecture / training procedure |
| 为显新颖而造词 | "a Semantic-Aware Multi-Scale Adaptive Synergy Module" | "We average features from three resolutions before classification."(确需消融再命名) |
| LLM 高频词串 | "It is worth noting that this finding further underscores the pivotal role of…" | "Removing the routing loss reduces accuracy by 3.1 points." |
| 方法名过度当主语 | "OmniNet improves… OmniNet enables… OmniNet demonstrates…" | "OmniNet improves retrieval accuracy by 2.4 points. The gain disappears when the memory branch is removed." |

高频词参考(**只在 surface pass 扫,且叠加其它信号才处理**):delve, pivotal, landscape,
realm, tapestry, showcase, underscore, "it is worth noting", "plays a crucial role",
"a wide range of", "rich set of", "seamless", "comprehensive".

`novel`、`robust`、`significant`、`substantial`、`multifaceted`、`transformative`、
`generalizes` 和 `consistent` 可能承载 novelty、统计、scope 或稳定性 claim。只有上下文证明
它们是无载荷评价时才改；节选中无法确认就判 `uncertain`。把 `In recent years` 等空前缀与
后面的 claim 分开诊断，不要因前缀可删就把整句都判 `change`。

---

## 2. 句法层

| 信号 | AI 式 | 更像研究者 |
|---|---|---|
| 假对立 | "This is not merely an efficiency improvement, but a fundamental rethinking of model adaptation." | "The adapter reduces training cost by 43%." |
| 自动 not only…but also | "The method not only improves accuracy but also enhances robustness." | "Accuracy increases by 1.7 points on the clean set and 3.2 points under 20% label noise." |
| 每句都显式连接词 | "However… Furthermore… Moreover… Consequently…" | "The dense baseline performs well in-domain. Its accuracy drops by 11 points on the shifted test set." |
| 连续尾部因果链 | "By leveraging adaptive routing, the model captures complex dependencies, thereby improving representation quality and ultimately enabling superior generalization." | "Adaptive routing selects two experts per token, which reduces cross-domain interference (Table 4)." |
| 元话语替代内容 | "In this section, we comprehensively investigate the effectiveness of our proposed approach." | "We compare the model with six retrieval baselines on Natural Questions and TriviaQA." |
| 三点式成瘾 | "The module is simple, efficient, and effective." | "The module adds 0.3% parameters and reduces decoding latency by 12%." |
| 一句扛四个认识层次 | "Our results demonstrate…, suggesting…, thereby establishing…, which paves the way…" | "The model improves AUROC from 0.81 to 0.86, consistent with the hypothesis that calibration benefits from class-balanced sampling." |

**好的句长变化来自信息负载,不是人为随机。不要为提高 burstiness 硬插短句。**

---

## 3. 段落与结构层

| 信号 | AI 式表现 | 更像研究者 |
|---|---|---|
| 每段同一微模板 | 每段"问题-方法-优点-总结" | 概览段先定义;消融段由问题开头;强结果段直接报结论;边界段先给反例 |
| 每段首句像标签 | "A second important challenge is…" "Another key aspect is…" | "Performance collapses when the retriever returns passages from the wrong domain." |
| 每段末自动综合 | 相邻段反复 "Taken together, these findings demonstrate…" | 一组证据完成后综合**一次**;普通段可以停在数字/观察/边界上 |
| 三处复述 | Abstract/Intro/Conclusion 都 "We propose X, consisting of A, B, C" | Abstract 给问题+方法+主结果;Intro 讲技术判断;Conclusion 讲证据边界与影响 |
| 所有结果等权 | 每个消融/数据集/case 篇幅相近 | 选一个主 claim 和一个 climax;次要 sweep 进 appendix |
| 按执行顺序写 Results | "We first ran A, then B, then C…" | 按读者相信主 claim 所需的顺序:主结果 → 关键替代解释 → 机制消融 → 边界 |
| 贡献列表机械 | "Our contributions are threefold" 后列方法/实验/结果三件必然存在的事 | 只列真正可区分的贡献;"做了大量实验"通常不是独立贡献 |
| 段长齐平 | 六段都约 110 词 | 段长服从任务:定义可能两句,复杂机制一整段,结果 punchline 可以很短 |
| 没有删枝 | 主文塞所有正确但不改变结论的实验 | 只留支持 abstract、挡强质疑、推进高潮或解释异常的实验 |
| **附录级细节进正文** | 正文写 "We used seed 42, 8 dataloader workers, and disabled cuDNN benchmarking." | 超参/工程/环境细节移入附录或复现说明;正文只留影响结论、影响公平性的设定 |

---

## 4. 修辞层

| 信号 | AI 式 | 更像研究者 |
|---|---|---|
| 立靶子造深刻感 | "Rather than simply improving performance, our method fundamentally changes how models reason." | "The method replaces token-level supervision with sequence-level rewards." |
| 证据不够却上升领域影响 | "This work paves the way for a new era of trustworthy artificial intelligence." | `locked` 保留 impact proposition 并交 audit；只有原稿已有 transfer 结果时才可另写该结果，不能用新 benchmark claim 替换原 claim |
| 防御性 hedge 过密 | "We do not claim that the method fully solves… Rather, our aim is merely to…" | "We evaluate confabulations from missing knowledge; systematic deception is out of scope." |
| 直接结果反而过度 hedge | "The results seem to suggest that the model may achieve an accuracy of 82.4%." | 标记为可能未充分利用证据；只有 `evidence-calibrated` 才可改为 "achieves 82.4%"，`locked` 保留 modality |
| 解释性判断写成事实 | "The gain arises because the router learns semantically meaningful specialization." | 若因果是显式 claim，`locked` 保留并交 audit；只有原稿另有已锚定的相关性命题时，才能单独写该观察，不能用它替换因果 claim |
| 装饰性比喻 | "The memory module acts as a cognitive compass navigating the model through a sea of information." | "The memory module retrieves the four highest-scoring previous states." |
| 替读者评价 | "Interestingly, our elegant design yields a surprisingly strong improvement." | 若原稿已有比较命题，可写 "A two-layer adapter remains within 0.2 points of full fine-tuning"；不要自行引入 `matches` |
| **纯防御性否定**(无人怀疑) | "Our method does not rely on reinforcement learning, and it is not a distillation approach." | 先判断 absence 是否为 content claim；若只是无功能元话语可删，若界定方法身份则保留 |
| **过度自我设限** | "We do not claim state-of-the-art; our goal is merely to explore…" | 若只是元话语可压缩；若限定 scope、novelty 或 comparison，`locked` 必须保留并放到合适位置 |

**区分两类对立**:虚假对立(没人主张过被否定的 X)应删;**真实技术对立**(如"神经网络
先拟合低频,而 relaxation method 在低频停滞",是方法设计的逻辑基础)**必须保留**。

---

## 5. 内容与证据层(最强,也最危险)

读者常不是因为词像 AI,而是因为"文字知道得比实验多"。

| 信号 | AI 式 | 更可信 |
|---|---|---|
| 无名 baseline | "Our method substantially outperforms existing approaches." | "On WMT14 En–De, the model reaches 28.4 BLEU, more than 2 BLEU above the previous best ensemble." |
| 少量数据称普适 | "The method consistently generalizes across diverse domains." | "The method improves accuracy on three image-classification datasets; cross-domain transfer was not evaluated." |
| significant 无统计含义 | "We observe a significant improvement." | "AUROC increases from 0.812 to 0.846; the 95% bootstrap CI for the difference is [0.018, 0.049]." |
| 结果与机制间缺实验 | "This demonstrates that hierarchical reasoning causes the improvement." | "The hierarchy ablation removes 2.6 points of the gain, though it does not isolate which level is responsible." |
| 引用当装饰 | "Transformers have revolutionized numerous fields [1–18]." | "Transformer decoders dominate autoregressive language modelling [1–4], but their KV-cache cost grows linearly with context length [5,6]." |
| 泛化/鲁棒/效率混谈 | "The method is robust and generalizable." | "Accuracy varies by <0.7 points across five seeds; an unseen domain remains 6 points below in-domain." |
| 限制段=免责模板 | "Despite promising results, our work has several limitations that future work will address." | "Evaluation is limited to English retrieval benchmarks, and all queries contain a single answer-bearing passage." |
| 复现信息与宣传不符 | 正文称 "reproducible" 但无 seed/版本/prompt/split/compute | "We used `gpt-4-0125-preview` from 12–19 March 2025; prompts and decoding settings in Appendix C." |
| 伪具体 | 模型补出原文没有的 seed/硬件/split/机制 | 缺失即标记,绝不猜:"The manuscript does not specify the number of seeds." |

**红线**:这一层的问题多数是**内容缺陷**,不是文风。发现 claim–evidence mismatch 分三类
(见 SKILL 的 C2 仲裁):*真实越界*(claim 超过证据)保留原句、标记、交独立审计,**不得**靠
削弱 claim 掩盖,**也不得**靠 advocacy 硬修;*表达造成的假 gap*(证据里已有 theorem/control
却没建立关系)在 `locked` 下可补强有锚点的结构关系;*证据未充分利用*(直接结果被多重 hedge)只在
`evidence-calibrated` 下提升到证据上限，`locked` 仅标记。

---

## 6. 全文分布层(burstiness / 方差 / 过度整齐)

现有材料最常忽略、但对"一眼 AI"最关键的一层。可用 `scripts/diagnose.py` 定位。

| 分布信号 | 典型表现 | 修改方向 |
|---|---|---|
| 句长方差过低 | 整节句长/从句数相近 | 让长度服从功能:短句给结论,长句装协议/机制,再短句落点 |
| 段长方差过低 | 每段像同一 prompt 生成的 90–120 词单元 | 合并重复段;允许定义/结果/边界段长度不同 |
| 段首模式重复 | 大量段以 "To investigate…" / "Furthermore…" / "In this section…" 开头 | 按功能用 claim-first / motivation-first / definition-first / protocol-first。**例外**:实验论文 Results 里 "We + 动作"(We evaluate / measure / benchmark)引出实验是社区惯例、高 FP,只在连续同构时才动 |
| 连接词密度过高 | 几乎每句显式标 However/Moreover/Therefore | 关系能由相邻事实推出时省略;真转折/因果/范围变化才保留 |
| 信息密度过平 | 每个结果都配等量形容词+解释+意义 | 让证据密度形成峰值:主结果最具体,次要更短,appendix 兜底 |
| 跨节声音不变 | Methods 也写成营销,Discussion 也像 Abstract | Method overview 用概念依赖，algorithm/protocol 子节可按执行顺序；Results 用证据关系；Discussion 用综合解释+边界 |
| 摘要-引言-结论高重合 | 大量整句/近义句跨节重复 | 保留同一 claim,改变章节功能,而非机械 paraphrase |
| 方法名分布异常 | 方法名每段出现 3–5 次,代词极少 | 正式引入后用无歧义 "the model / the router / the loss";别为避重复换术语 |
| "完美度"均匀 | 连局限/失败/开放问题都写得同样圆满闭合 | 允许真正未解决的问题停在具体边界,不硬补宏大 future work |
| 标点机械 | 每段一个破折号+一个分号+一个三项列表 | 单个标点不是信号;只有跨段重复的同一修辞形状才处理 |

**可统计但不可硬优化**:各节句长均值/标准差/变异系数、段长分布、重复段首/四元词组/模板
短语、句首 discourse marker 比例、abstract/intro/conclusion 语义重合、方法名/模糊代词/
评价形容词密度、每个主 claim 附近是否有数字/baseline/figure/citation 锚点。
**指标只定位候选,不能规定"句长标准差必须 > X"——否则只是造出另一种机械文风。**

---

## 7. 社区词汇与命名惯例层(register / lexicon)

"圈外感"的主要来源:**用词都对,但不是社区写论文的习惯说法**;或把内部实验代号、非正式
命名带进正文。不改变语义,却让审稿人一眼觉得"作者不像圈内人"。完整对照见
[community-lexicon.md](community-lexicon.md),这里给三类问题的识别框架:

1. **通用重词惯性**:utilize / leverage / delve / showcase / methodology / plethora →
   社区更常用 use / study / show / method / many。不是禁用,是别每处都用重词。
2. **领域固定术语被换成同义非惯用说法**:社区固定说 fine-tune / ablation / zero-shot /
   checkpoint / backbone / downstream / logits,AI 可能写 fine-adjust / component-removal
   study / evaluation without examples / saved model state / base network——意思对,但不是
   社区的词。固定术语要用社区的固定形式。
3. **命名不符社区习惯**:实验代号(`Experiment Set Gamma` / `config_A2`)泄漏进正文;或用
   `audit` 这类跨语域词写普通 ML 分析(社区说 analyze / inspect / examine / probe)。

判断法:一个词/命名,问"我近两年在本社区顶会论文里见过这说法吗?"。没把握就换成确信社区在
用的说法,或对照该子领域近期论文。**不确定 referent 就标记,不猜**(见 C4/C1)。

---

## 8. 作者投入层(authorial voice)

这一层只对完整 manuscript 有意义；excerpt 不得据此推断全文缺少主线。识别的是证据组织是否
服务于明确 thesis，而不是作者是否“像 AI”。全文论证重建见
[manuscript-reconstruction.md](manuscript-reconstruction.md)；claim 校准、materiality 和 reader-belief
gate 见 [advocacy-voice.md](advocacy-voice.md)。

| 候选信号 | 需要检查的问题 |
|---|---|
| 所有实验等篇幅 | 哪些直接支撑 headline、排除主要替代解释或界定边界？ |
| 按执行顺序罗列 | 当前顺序是否符合读者验证主 claim 的依赖关系？ |
| Discussion 平均用力 | 是否有 evidence pack 支持的 1–2 个结果值得深入解释？ |
| 直接观测被多重 hedge | modality 是原 claim 的组成部分，还是可由独立证据校准？ |
| limitation 只有道歉模板 | 能否具体说明已验证范围与未验证外推？ |
| 负面结果位置异常 | 它相对当前 claim 是 M1、M2 还是 M3？ |

完整稿在 `reconstructive + locked` 下即可重排、relation repair 和 source-grounded relocation；
只有改变 claim、modality 或 evidence framing 才需要 `evidence-calibrated`。M2–M3 必须留在主文，
不能因缺少 evidence pack 而把全文结构问题降级成只诊断不执行。
