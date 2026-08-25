# 人类顶级论文的声音(校准用)

不是让你模仿句子,而是识别"句子为什么有力",据此判断改写方向。例句取自公开的经典
ML/AI 论文与 Nature 系方法论文,风格特征真实。

**权限栅栏**：本文件只校准 presentation，不覆盖 `SKILL.md` 的 claim 策略。`locked` 下必须保留
原稿的 modality、scope、因果/相关、比较口径、novelty 和 impact proposition。下面出现的强结果句
只说明证据充足时的写法，不能作为 `may/suggests/is associated with` 自动升级为
`shows/demonstrates/causes` 的许可证。若原稿显式 claim 与证据不匹配，保留并交 audit；不要借
humanization 静默强化、削弱或删除。

## 导航

- 证据与修辞总规
- 十个校准特征
- 节奏、hedge、效率 claim 与语气校准

## 一条总规:证据越强,修辞越可以安静;证据越弱,越不能用修辞补重量

AlphaGeometry:
> "AlphaGeometry solves 25, outperforming the previous best method that only solves ten problems…"

没有 `remarkably` / `groundbreaking` / `transformative`。数字和比较对象已经够。

---

## 10 个与 LLM 默认文风差异最大的特征

### 1. 敢用极短句提出真正的问题
ResNet 开篇:
> "Deeper neural networks are more difficult to train."

没有先说深度学习巨大成功,没有列三个挑战。一个具体矛盾就足以启动论文。LLM 默认更可能
写 "Despite the remarkable success of increasingly deep neural architectures, effectively
optimizing such models remains a significant and multifaceted challenge."——更顺,信息更少。

### 2. 用一个决定性结构差异定义方法
Attention Is All You Need:
> "We propose a new simple network architecture, the Transformer, based solely on attention
> mechanisms, dispensing with recurrence and convolutions entirely."

关键不是 `new`,而是 `based solely on attention` 和 `dispensing with recurrence and
convolutions`——方法由**可检验的结构选择**定义,不靠模块名堆叠。

### 3. 强 claim 落在命名 benchmark + 具体数字上
> "On the WMT 2014 English-to-German translation task, our model achieves 28.4 BLEU…"

AlphaFold:
> "the first computational method that can regularly predict protein structures with atomic
> accuracy even in cases in which no similar structure is known."

同时给出对象、条件、强度、难例。LLM 默认常只剩 "significantly outperforms state-of-the-art"。

### 4. 由观察或研究问题驱动,不由模板驱动
Chinchilla:
> "We investigate the optimal model size and number of tokens… under a given compute budget."
> "We find that current large language models are significantly undertrained…"

问题 → 测量 → 结论,不是"背景 → 挑战 → 提出模块 → 列三项贡献"。

### 5. 术语普通、稳定,不追求同义词丰富
ResNet 始终围绕 `residual learning` / `residual function` / `identity mapping`;Transformer
围绕 `attention` / `encoder` / `decoder`。重复关键术语让概念边界稳定。LLM 反而爱把同一
东西换成 framework/system/paradigm/architecture,显得词汇丰富却身份模糊。

### 6. 结果句强,范围句谨慎(而且分开)
GPT-3:
> "Here we show that scaling up language models greatly improves task-agnostic, few-shot performance…"
> "we also identify some datasets where GPT-3's few-shot learning still struggles…"

测到的直说,未解决的也直说。LLM 默认爱在**每句里同时**放一个强动词和一个 hedge,姿态混乱。

### 7. 允许节奏不对称
典型人类段落:短问题句 → 一句较长的机制/条件 → 一句数字结论。GenCast 把多个尺度数字塞进
长句,最后落在:
> "…in 8 minutes."

人类式 burstiness 是信息设计,不是随机句长。

### 8. 限制具体到失败模式
GPT-3 不止说 "future work is needed",而指出 few-shot 仍失败的**具体数据集**和大规模网络
语料带来的方法问题。AlphaFold 把强度限定为 "…in a majority of cases…"。好的 limitation 是
**边界模型**:读者知道方法在哪些条件下成立、哪些条件下还不行。

### 9. 作者主动决定什么不写
经典论文有清晰主线,不把每个正确实验都写成同等重要的"贡献":
- ResNet:degradation problem → residual formulation → depth experiment
- Transformer:去 recurrence/convolution → attention-only → quality 与并行性
- GPT-3:scale → in-context learning → 广度与局限
- AlphaFold:50 年瓶颈 → atomic accuracy → CASP14 与结构生物学意义

这种选择性是自动流水线最难模拟的作者判断。

### 10. 最强结果配最安静的句子
GNoME:
> "Our work represents an order-of-magnitude expansion in stable materials known to humanity."

句子短、动词普通、名词强。大话不靠大形容词,靠强 noun phrase。

---

## 可复用的节奏与克制手法

**句长节奏**:让长度服从信息负载。短 claim、较长的条件或比较、再落到具体观察是一种常见
效果，不是必须复刻的三句模板。

**直接结果与 scope 分开**：当原稿已将结果表述为直接观测，或 `evidence-calibrated` 明确授权时，
可以用强结果句 "AlphaGeometry solves 25…"，再用 "approaching the performance of…" 限定 scope。
`locked` 下不能据此删除原稿的 hedge。

**宏大句带刹车**:RFdiffusion "…approach and, in some cases, surpass what natural evolution
has achieved."——`in some cases` 是刹车。

**能用时间/数量/历史说的,不用形容词**:"the 38-year interval between… 1962 and… 2000"
比 "antibiotic discovery is slow" 有重量。

**efficiency claim 带 hardware + task size**:ProteinMPNN "1.2 sec vs 258.8 sec on a single
CPU for a 100 residue protein"——防止读者怀疑硬件不公平或任务规模模糊。

**声音太吵的信号**:一页里 remarkably / significantly / substantially / dramatically 出现
太多,句子就像 grant proposal。保留一两个真正需要 emphasis 的地方。

**confident 不是 arrogant,restrained 不是 timid**:
| 傲慢 | 更好的自信 |
|---|---|
| "Our method revolutionizes medical AI." | 写出实际验证的临床任务、比较对象和范围 |
| "We solve molecular design." | "zero-shot construction of compound libraries tailored to…" |
| 胆怯 | 更好的克制 |
| "Our method may possibly be useful." | `locked` 可压成 "Our method may be useful"；只有原稿已有 anchored benchmark result 且 `evidence-calibrated` 授权时才写 `outperforms` |
| "The results seem to suggest…" | `evidence-calibrated` 且证据直接时才可写 "These results show…"；`locked` 保留原 modality |

Taste 是**校准过的力度**,不是一味谦卑也不是一味吹。
