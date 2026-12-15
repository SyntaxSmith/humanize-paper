# Evidence-calibrated authorial voice：有主次，但不改变证据上限

本文件主要用于 `evidence-calibrated` claim 策略，包括 `review-aware` 下已获授权的表达力度校准。
完整 manuscript 的 source-grounded 结构重建由
[manuscript-reconstruction.md](manuscript-reconstruction.md) 负责，不需要独立 evidence pack，也
不应因缺少 evidence pack 降级为局部润色。本文件管理的是 claim 强度、证据校准、materiality 和
reader-belief，而不是决定是否允许跨节重构。以 `SKILL.md` 的权限与 C0–C9 为上位契约。

Authorial voice 不是隐藏弱点，而是让论文围绕一个明确 thesis 组织真实证据：强证据得到合适
位置和篇幅，次要结果不抢主线，限制按其 materiality 披露。任何改动都必须通过 reasonable-
reader belief test：完整阅读证据后，读者可以感到作者做了有利但真实的选择，不能被诱导形成
与证据相反的认识。

## 导航

- 前置材料；三层分离；进攻面；防守面
- Materiality；Evidence ceiling；Advocacy ledger
- Section-aware stance；Authorial safety gate

## 前置材料

本策略用于有明确授权的 claim、modality、scope 或证据解释修正。局部修正只需原句、具体问题、
支撑修正的表格/定理/结果记录及授权，不要求全文 thesis，也不自动获得跨节重排权限。

全文级校准再结合 thesis、最有解释力的正反证据、不能动的内容和 venue/篇幅约束。已有材料
足够就直接使用，不让作者重复填写。材料不足时只停止受影响的校准；其他工作按已有授权继续，
不能因局部纠错受阻而启动全文重构。

## 三层分离

| 层 | 内容 | 权限 |
|---|---|---|
| Evidence set | 做了什么、测到什么、证明什么 | 不可改 |
| Entailment envelope | 证据最多允许断言到哪 | 不可越界 |
| Presentation policy | 先说什么、放哪、多少篇幅、什么姿态 | 按结构授权可突出已有证据与比较；本模式额外校准 claim 姿态与解释型 framing |

不要把 presentation policy 写成“把不利信息圆过去”。合法操作必须同时保留事实、scope、
聚合口径和 material disclosure。

## 进攻面：组织与强调

按读者验证主 claim 所需的顺序组织，而不是按实验执行顺序堆放：

1. 主结果；
2. 排除主要替代解释的 control；
3. 机制或关键消融；
4. 适用边界与异质性。

`reconstructive + locked` 已可依据完整稿跨 section 重构、合并重复内容和移动已有证据。本文件
额外允许的是 evidence-calibrated 的 claim 强度、novelty、scope 与解释型 framing 校准。单纯突出
已有比较不需要额外 claim 权限。主要替代解释的 control 至少为
M2，必须留在主文。不要省略任何科学 claim；只压缩重复表述、M0 残留或已在表图完整呈现的低层
细节。

示例中的数字全部来自同一 evidence record：

```text
平铺：Across A, B, C, D, and E, the changes are +3.1, +0.4, 0.0, +2.8,
      and -0.6 points, respectively.

有主次：The largest gains occur on A and D (+3.1 and +2.8 points). Changes on
        B (+0.4), C (0.0), and E (-0.6) are smaller (Table 3).
```

不要添加“因为 baseline overfits”之类的解释，除非 evidence pack 有对应分析。

## 防守面：准确框定限制

把模板化道歉改成具体边界；不要把 M2–M3 包装成“orthogonal”或 future work。

先交代影响解释的条件，直接报告成立的结果；未验证的外推只在可能误读处说明，不要求每段以
免责声明收尾。定理假设之外的正向经验信号仍应保留为相应条件下的观察，不能只剩“无理论保证”，
也不能升级成定理结论。所有解释必须有证据锚点。

```text
模板化：A major limitation is that the experiments use a synthetic environment.

具体化：The synthetic environment permits controlled interventions on reward sparsity.
        Whether the result transfers to open-ended environments remains untested.
```

只有实验确实控制了 reward sparsity 时，才可使用第一句。否则保留中性事实：
`The experiments use a synthetic environment.`

### 高风险 frame 及前提

| 表述 | 必须存在的证据锚点 |
|---|---|
| `isolates X` | 实验明确固定或移除了与 X 混杂的主要变量 |
| `controlled setting` | 能指出控制了什么以及如何控制 |
| `bridges A to B` | 有显式定理、映射或实验链连接 A 与 B |
| `orthogonal to the main claim` | 改变该维度不会改变 claim 的真假或适用范围 |
| `competitive` | 有明确 comparator 和预先说明或社区认可的容差 |
| `matches` | 有明确且有依据的等价或实际可忽略差异标准，比较结果在对应条件下支持该标准；仅有 CI 或差异不显著不够 |
| `complementary` | 方法确实可与 comparator 共用，而非仅性能较差 |
| `future work` | 缺失证据不是 headline claim 成立的必要条件 |

没有锚点就禁止使用；不要用积极名词替代论证。

## Materiality

相对具体 claim 分级；存疑向上分级。

| 级别 | 定义 | 位置 |
|---|---|---|
| **M3** | 不披露会使 headline claim 为假或严重误导 | Abstract 或紧邻主 claim |
| **M2** | 影响 scope、稳定性、可信度或实用性 | 主文 Results/Discussion |
| **M1** | 不改变核心结论的低层异质性或完整 per-run/config | 附录、表注或脚注 |
| **M0** | 无科学意义的运行残留、重复记录 | 可删除 |

同一事实会随 claim 改变级别。单个负 seed 对 `mean improves` 可能是 M1；对 `every run
improves` 则直接反驳 claim，至少为 M3。不要静态地把“per-seed”全部归入附录。

## Evidence ceiling 与 modality

先判断证据是否支持该种命题，再选择动词强度。结果变化不自动支持机制解释；没有针对机制的
证据时，把 `establishes the mechanism` 改成 `suggests the mechanism` 仍可能越界。已有授权时
改为实际获得支持的观察；`locked` 下保留并报告问题，不能用弱动词掩盖缺口。

等价也不能靠措辞获得：若差值的 CI 为 −5 到 +5 个百分点，而有依据的等价界限为 ±1 个百分点，
该结果不能支持 `matches`。统计等价需由相应分析支持；实际相当需明确适用标准和不确定性。
不得看完结果后临时发明容差；区间包含零或检验不显著，都不单独证明等价。

| claim 类型 | 最高表述 |
|---|---|
| 直接观测 | `achieves/improves/reduces`；必须保留范围与聚合口径 |
| 统计比较 | `outperforms/exceeds` 需 comparator 与合适 uncertainty；否则写 `higher mean` |
| 观察性解释 | 证据确实针对该解释时可用 `supports/is consistent with`；仅有性能变化不能据此补机制 |
| 因果 | 只有受控干预、识别设计或证明才写 `causes/leads to` |
| 泛化 | 不超过实际任务、分布、规模、模型与定理假设 |

`locked` 保持原 modality。只有 `evidence-calibrated` 可以把 `may improve` 校准为 `improves`，
且必须同时满足：结果是直接测量；范围和聚合口径明确；证据锚点进入 ledger；invariant checker
报出的 modality change 已人工通过。不能把 `associated with` 改成 `drives`，也不能把
`competitive` 改成 `matches`。

## Advocacy ledger

局部证据校准内部简记原句、证据、授权及修改前后命题即可；语义保持的小改动不建完整 ledger。
全文级校准或改变证据组织的重构可按以下字段记录，不为每次词句压缩重复填写：

```text
source span / affected claim / evidence anchor / evidence ceiling / adverse fact /
aggregation and scope / materiality / operation / old and new location /
required qualifiers / reader-belief before and after / gate: PASS|BLOCK
```

默认不要把 ledger 混入干净稿。用户要求 change log 或安全审计时再输出。

## Section-aware stance

| 章节 | 合法姿态 |
|---|---|
| Title/Abstract | 给出 headline、准确范围和代表性结果；M3 紧邻主 claim |
| Introduction | 建立有引用支持的 gap，解释真实设计选择 |
| Methods | 中性、可复现，不营销 |
| Results | 直接报告观测；按 materiality 展开异质性 |
| Discussion | 深挖最有解释力的结果，同时说明边界 |
| Limitations | 具体、成比例，不道歉也不遮掩 |
| Appendix | 完整披露复现细节和 M1 异质性 |

## Authorial safety gate

复检范围随改动影响而定。局部校准检查原句、直接证据与 diff；全文级校准可请独立视角结合
ledger 检查以下相关项。不因一次局部纠错重跑全稿审计，不为已核实的判断启动重复审核循环：

1. 数字、符号、单位、baseline、不确定性和实验状态是否保持；
2. scope、否定、因果/相关、比较方向是否保持或有显式证据授权；
3. 是否暗示做过未做的真实、端到端或额外评估；
4. M2–M3 是否仍在主文且易发现；
5. 读者是否会误以为每个 seed、任务或样本都改善；
6. 高风险 frame 是否都有具体证据锚点；
7. aggregation unit、分母、样本范围、run/checkpoint 选择和时间窗口是否保持；
8. 全部记录是否会让合理读者对 headline 产生与证据相反的理解。

任一项不能确认就回滚该处或标人工裁决。`mean-positive` 不等于 `positive across runs`；
`on average` 不等于 `consistently`；`best checkpoint` 不等于 `final performance`。
