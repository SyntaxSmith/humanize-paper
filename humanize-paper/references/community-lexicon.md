# 社区词汇与命名惯例(register / lexicon)

这是"圈外感"的主要来源:**用词都对,但不是本社区写论文的习惯说法**;或把内部实验代号、
非正式命名带进正文。它不改变语义,却让审稿人一眼觉得"作者不像这个圈子的人"。

## 导航

- 修改自由度与 `audit` 案例
- 通用学术重词；领域固定术语
- 重复句架与标点形状
- 实验代号与工件命名
- 中文学术写作 pattern（中文稿件必读）

## 两类修改,自由度不同

- **通用学术重词**(中自由度):按上下文简化。不是禁用,是别每处都用重词。
- **领域固定术语**(低自由度):确认 referent 后统一到社区术语;**不确定就标记,不能猜**。
  错误地把两个不同概念合并,比留一个难看的词严重得多。

**绝不替换**:正式方法名、引用标题里的原词、代码 API、公式符号、作者有意定义的新概念。

优先对照用户提供的目标 venue 论文或同子领域原稿。若需要核实当前惯例且允许检索，抽样近期
一手论文；无法核实时保留原词并标 `uncertain`，不要凭印象替换。

---

## 一个典型案例:`audit`

在普通**分析 / 诊断 / 检查**语境中，`audit / audited / auditing` 往往带入合规或安全语域；
`analyze / inspect / examine / diagnose / probe / characterize` 通常更准确。不要据此机械替换：

> analyze · inspect · examine · diagnose · probe · characterize · study · check

| AI 式 | 社区式 |
|---|---|
| "We audit the model's failure modes." | "We analyze the model's failure modes." |
| "an auditing framework for representations" | "a method for probing representations" |
| "We audit each layer's contribution." | "We examine each layer's contribution." |

**Nuance**:`audit` 在少数语境确实是地道词,**看语境决定改不改**:
- **分析语境**(analyze the model's behavior/representations/errors)→ 用 `audit` 是圈外感,
  换 analyze / inspect / examine / probe。
- **合规/问责语境**:fairness/bias `auditing`、safety `auditing`、dataset/`model auditing`
  → 保留。
- **系统/软件语境**:`audit log`、`audit trail`、`append-only audit`、`auditable`(记录
  操作历史)→ **保留**,这是系统论文的固定术语。

实测例(某 MLIP-agent 系统论文):"keeps an **append-only audit**" / "the **audit log** is
append-only" / "keep operation **auditable**" 三处全部**正确保留**——它们是系统 audit log,
不是"分析类 audit"。**教训:不能按词表机械替换 `audit`;先判断是分析、合规还是系统语境。**
这个词也提醒:给内部工具起的名字(很多 pipeline 就叫 xxx-audit)不要顺手带进论文正文。

---

## 1. 通用学术重词 → 社区常用写法

| AI 惯性词 | 社区更常用 | 为什么社区少这样说 |
|---|---|---|
| utilize | use | 只增正式感,不增含义 |
| leverage X | use / build on / exploit X | 把"使用/继承/利用"混在一起;按真实关系选动词 |
| delve into | examine / analyze / study | 像科普过场,不像实验动作 |
| showcase | show / report / present | 带宣传展示意味 |
| methodology | method / approach / protocol | ML 里 methodology 指整套方法论,不是一个模型 |
| a plethora / myriad of | many / several / 精确数量 | 夸饰数量,不给范围 |
| pivotal / paramount | important / necessary / 具体后果 | "重要"最好由依赖或数字体现 |
| plays a crucial role in | is required for / improves / controls | role 模糊了具体机制 |
| facilitates | enables / reduces / allows | 应说明降低了什么限制 |
| underscores / highlights | shows / indicates / 删除 | 常用于替作者评价结果,而非报告结果 |
| elucidates | explains / identifies / characterizes | 易夸大机制理解程度 |
| in the realm of | in | 无额外语义 |
| with respect to | for / on | 多数情况可直接命名比较维度 |
| in order to | to | 只在避免歧义时用完整形式 |
| seamlessly integrates | combines / 写明接口 | "seamless" 是未验证的体验判断 |
| comprehensive / extensive | evaluation on N datasets and M baselines | 覆盖范围要用数字证明,不用形容词 |
| novel framework | 具体结构差异 | novel 不是技术描述 |
| significant improvement(非统计) | statistically significant 或具体数值 | 易混淆统计显著与一般重要 |
| demonstrates the effectiveness of | improves X from A to B | "有效"应拆成可检查指标 |
| **audit**(一般分析语境) | analyze / inspect / examine / probe | 属合规/安全语域,ML 分析不用(见上) |

示例 — Before:"We utilize a novel methodology that leverages contextual information to
facilitate robust prediction." → After:"We use retrieved passages to predict the answer.
Retrieval improves exact match from 41.2% to 46.8%."

---

## 2. 领域固定术语(被换成同义但非惯用说法)

社区有固定词,AI 常写成解释性转述——意思对,但边界模糊、像在给术语做讲解。确认 referent
唯一后统一到固定词;首次出现保留必要定义。

### LLM / NLP
| 非惯用转述 | 社区固定说法 |
|---|---|
| fine-adjust the model | fine-tune |
| learning from examples in the prompt | in-context learning |
| evaluation without examples | zero-shot evaluation |
| learning with a few examples | few-shot learning |
| instruction-based fine-tuning | instruction tuning |
| word units | tokens / subword tokens |
| unnormalized output scores | logits |
| next-word distribution | next-token distribution |
| vector representations(笼统) | embeddings / hidden states(二者不同,别混) |
| saved model state | checkpoint |
| input capacity / context span | context window / context length |
| output generation stage | decoding |
| external knowledge search component | retriever |
| retrieval-assisted generation | retrieval-augmented generation (RAG) |
| examples included in the context | demonstrations |
| response randomness coefficient | temperature |
| reasoning text | chain of thought / rationale / scratchpad(按论文定义选) |

### 计算机视觉
| 非惯用转述 | 社区固定说法 |
|---|---|
| base feature extractor | backbone |
| prediction module on top | head / prediction head |
| rectangular object region | bounding box |
| overlap ratio | intersection over union (IoU) |
| pixel-wise class prediction | semantic segmentation |
| highest-probability class accuracy | top-1 accuracy |
| region candidate network | region proposal network (RPN) |
| image patch projection layer | patch embedding |
| frozen visual feature extractor | frozen backbone / frozen image encoder |
| prediction with multiple transformed test images | test-time augmentation (TTA) |

### 强化学习
| 非惯用转述 | 社区固定说法 |
|---|---|
| sum of rewards | return |
| discounted sum of future rewards | discounted return |
| state score / state-action score | state-value V(s) / action-value Q-function |
| action probability model | policy |
| data-collection strategy | behavior policy |
| experience memory | replay buffer |
| interaction sequence | trajectory |
| sampled interaction segment | rollout |
| number of training interactions | environment steps / frames |
| randomness encouragement term | entropy bonus / entropy regularization |
| data efficiency | sample efficiency |
| action network and value network | actor and critic(仅 actor–critic 架构) |

### 优化 / 训练
| 非惯用转述 | 社区固定说法 |
|---|---|
| learning speed parameter | learning rate |
| learning-rate changing plan | learning-rate schedule |
| initial gradual increase | learning-rate warmup |
| parameter shrinkage | weight decay(确为 weight decay 时) |
| limiting gradient magnitude | gradient clipping |
| combining gradients across mini-batches | gradient accumulation |
| half-precision computation | mixed-precision training |
| stop training based on validation | early stopping |
| parameter configuration exploration | hyperparameter sweep / grid search |
| train from random values | train from scratch / random initialization |
| keep the encoder unchanged | freeze the encoder |
| optimize the entire network jointly | train end to end |
| repeat training with different randomness | run N random seeds / N independent runs |

### 理论
| 非惯用转述 | 社区固定说法 |
|---|---|
| upper / lower limitation | upper / lower bound |
| proof by inconsistency | proof by contradiction |
| convergence speed | convergence rate |
| amount of samples needed | sample complexity |
| calculation complexity | computational / time complexity |
| generalization difference | generalization gap |
| optimal point | minimizer / maximizer |
| stable point | stationary point / fixed point(定义不同,别合并) |
| very likely | with high probability |
| the same up to constants | up to constant factors / Θ(·) |

**注意**:规范化理论术语时,只有原证明真正支持时才写 rate、O(·)、with high probability。
不能从普通描述里自行补出渐近结论。

---

## 3. 重复句架与标点形状

不要猜文本由哪个模型生成。只检查某种句架是否在同一稿件中重复、空载或与证据不匹配；单次
出现不是 finding，来源归因也不是本 skill 的目标。

| 候选形状 | 处理条件与方向 |
|---|---|
| `In this work, we...` | 连续承担相同功能时，改为具体 task、observation 或 result |
| `It is worth noting that...` | 删除空前缀；若整句无命题则删整句 |
| `Recent advances in X...` | 不服务当前问题时，换成具体失败模式或删除 |
| `To address this challenge...` | challenge 已清楚且重复时，直接说明设计 |
| `Our method leverages...` | 按真实关系选 `uses/builds on/conditions on/retrieves from` |
| `robust and generalizable` | 视为 claim-bearing；缺证据时标 `uncertain`，不要擅自拆写 |
| `not only... but also...` | 两端都有证据才保留；否则按真实 claim 重写 |
| `Taken together...` | 只在完成一组证据时使用，不要段段综合 |
| 连续 em dash 或分号 | 只有跨段重复同一修辞形状时才检查；不要设每段配额 |
| `The problem:` / `The key insight:` | 正文里反复出现时写成完整句子；正式小标题保留 |
| `Importantly/Crucially/Notably` | 若只替作者评价则删；若标记真实逻辑优先级则保留 |
| rule of three | 不为凑三项保留弱项，也不删除有独立证据的第三项 |
| `This matters because...` | 关系明显时删元导航；否则直接写有证据的关系 |
| `Here's/Let's/the thing is` | 清除对话腔，保留命题 |
| `principled/clean/elegant` | 只有能换成原文已给出的具体属性时才换 |
| `bridges/orthogonal/isolates` | 视为高风险 claim；按 advocacy-voice 查证据前提 |

诊断时描述“重复模板/标点形状”，不要输出“某模型强信号”或作者来源概率。

---

## 4. 实验代号 / 工件命名泄漏

正文出现 pipeline 内部代号(`Experiment Set Gamma`、`run_v3_final`、`config_A2`、
`exp_07_seed42`、`checkpoint_85000_best`、wandb/slurm id、绝对路径)时,读者无法知道
`Gamma`/`A2`/`v3` 各改了什么——这些名字反映执行历史,不是科学语义。

**处理流程**:
1. 建 artifact ledger:`raw_id → changed_factors → semantic_role → public_label → 用在哪`。
2. 按科学语义重命名:`config_A2`(memory=false)→ "w/o memory" / "memory ablation";
   `run_v3_final` → "the 70B DPO model"(配置确认后);`checkpoint_85000_best` →
   "the validation-selected checkpoint";`Baseline-3` → 实际方法名或 "dense baseline"。
3. **跨工件统一**替换:正文、caption、table row、appendix、图 label、repo README 一起改,
   别只改正文留下 Table 4 里的 `A2/Gamma`。
4. 需要时在复现说明保留映射:"The `no_memory` config in the released code corresponds to
   the 'w/o memory' ablation in Table 4."

**可保留**:正式方法名、社区已知模型版本(`Llama 3.1 70B`)、benchmark 官方 split 名、
有科学语义的 config(`ViT-B/16`、`ResNet-50`)、论文正式定义并持续使用的实验条件。
**不保留**:执行顺序、内部版本史、`final/fixed/new/best`、机器名/job id、未定义的希腊字母组。

**不盲目重命名**:若 `config_A2` 与 `config_A3` 的差异无法从记录确定,停止自动替换并标记
`Unresolved artifact identity`,别猜。错误合并两个 run 比留难看代号严重。

Before:"Experiment Set Gamma confirms that run_v3_final substantially outperforms config_A2."
After:"In the long-context evaluation, the DPO-trained model outperforms the memory ablation
by 3.2 exact-match points."

---

## 5. 中文学术写作 pattern

英文 pattern 表覆盖不了中文稿件的主要模板痕迹。中文的"一眼 AI"集中在四类：否定-对照句架的
高频复用、对仗排比、特定标点形状和填充短语。判定原则与英文部分相同：单次出现不是 finding，
同一家族在全稿重复出现才是风格指纹；逻辑确需的对比保留，改写其中逻辑最弱的一两处，而不是
全部清除。中文术语漂移同样按 C4 处理：同一概念全稿统一一个中文译名（例如"委员会不确定度"
不与"集成不确定度"混用），组件名与检查名要能从上下文区分。

### 否定-对照家族

| 候选形状 | 处理条件与方向 |
|---|---|
| 不是……而是…… | 定义性对比、诚实的范围限定保留；全稿超过约三处即构成可识别模式，改写逻辑最弱者（正面陈述"X 是……"，或改写为因果句、并列句） |
| 在于……而不在于…… | 同上；常可改为"负担／差异／关键来自……"式正面句 |
| 而非／而不是 | 与全稿其他否定-对照句合并计数；避免相邻两节各出现一次以上 |
| 不是……，是…… | 口语化变体，正式稿改写 |

### 对仗与排比

| 候选形状 | 处理条件与方向 |
|---|---|
| 分号连接的三个以上并列短句 | 真实平行设计（消融、对照、多后端）保留；装饰性排比改为完整陈述 |
| 同一句式段内重复三次以上 | 按信息负载重排句式；不打散真实平行的实验叙述 |
| 四字格连用 | 无具体命题载荷时删除 |

### 标点形状

| 候选形状 | 处理条件与方向 |
|---|---|
| 破折号"——" | 中文正文里高频使用是模板痕迹；插入说明、补充定义优先用逗号、冒号或括号。数值区间号"–"与图注表注中的用法不在此列 |
| 冒号引出三段以上的排比清单 | 改为完整句子叙述 |

### 填充短语与抽象名词堆砌

| AI 式 | 社区式 |
|---|---|
| 对……提出了较高／更高要求 | 写明要求的具体内容 |
| 具有重要的理论意义与应用价值 | 删除，或写明具体后果 |
| 发挥着重要作用／扮演着关键角色 | 写明具体机制或依赖关系 |
| 进行……的研究／开展……的工作 | 直接写做了什么 |
| ……等问题／……等挑战（无指代） | 点名问题 |
| 值得注意的是／综上所述／总而言之 | 删除空前缀 |
| 在一定程度上 | 删除，或写明具体程度 |
| "的"字长链超过三层 | 拆句或补出动词 |

---

## 与优先级的关系

社区词汇/命名的修改属于 C7(清晰与自然),但**受 C1–C4 压制**:替换任何术语前确认它不是
数字、引用原词、锁定的 claim 术语或作者定义的新概念。领域固定术语的统一同时服务 C4(术语
身份)——一个概念一个 canonical term。不确定 referent → 标记 uncertain,不猜。
