# 端到端安全改写示例

本例演示 `excerpt + local + locked`。原文已经包含全部事实；改写不从论文别处搬运数字，也不根据
常识补机制。若输入是完整 manuscript，跨节移动现有证据应进入 `reconstructive + locked`；只有
改变 claim 强度、scope 或 evidence framing 才需要独立 evidence pack。

作者同时明确：`important paradigm`、`significant and multifaceted challenge`、`broad potential`
以及 `novel and robust` 都只是占位评价，不承载 field-status、impact、novelty、scope 或 robustness
claim。没有这项逐项确认时，应保留相应表述并在 detect 中标 `uncertain`。

## 原文

> In recent years, parameter-efficient adaptation has emerged as an important paradigm.
> It is worth noting that full fine-tuning a 7B model stores 28 GB per task. However,
> standard adapters reduce this cost but lose 2–4 accuracy points relative to full
> fine-tuning on eight GLUE tasks. To address this significant and multifaceted challenge,
> we introduce LoRA-Route, which trains 0.3% of the parameters and remains within 0.5 points
> of full fine-tuning on the same eight tasks. Notably, its gains over standard adapters are
> 3.2 points on RTE and 2.7 points on MRPC, compared with 0.1–0.4 points on the other six
> tasks. Taken together, these remarkable results demonstrate the broad potential of our
> novel and robust framework.

## Local 改写

> Full fine-tuning a 7B model stores 28 GB per task. Standard adapters reduce this cost but
> lose 2–4 accuracy points relative to full fine-tuning on eight GLUE tasks. LoRA-Route
> trains 0.3% of the parameters and remains within 0.5 points of full fine-tuning on the
> same eight tasks. Its gains over standard adapters are largest on RTE and MRPC (3.2 and
> 2.7 points), compared with 0.1–0.4 points on the other six tasks.

## 为什么安全

| 改动 | 判断 |
|---|---|
| 删除时代背景、`important paradigm` 和 `It is worth noting` | 只有 `In recent years` 与元话语可直接删除；`important paradigm` 依赖本例的作者确认 |
| 保留 adapter 的 cost–accuracy 对立 | 真实技术对立，不能按 `but` 机械删除 |
| 删除 `significant and multifaceted` | 依赖本例作者确认；真实稿中它可能承载问题重要性或 scope claim |
| 让 RTE/MRPC 成为段落落点 | 所有数字和 comparator 已在原文；没有改段落顺序或跨节移动 |
| 删除结尾宏大综合 | 依赖作者确认 `broad potential` 不是 impact/scope proposition；否则保留并交 audit |
| 删除 `novel and robust` | 仅因为本例明确规定这两个词不是作者要保留的 novelty/robustness claim；真实节选中无法确认时应保留并标 `uncertain` |

锁定内容前后保持：`7B`、`28 GB`、`2–4`、`eight GLUE tasks`、`LoRA-Route`、`0.3%`、
`0.5`、`RTE`、`MRPC`、`3.2`、`2.7`、`0.1–0.4`、`six tasks`。modality、比较方向和聚合口径
也未改变。

`verify_invariants.py` 对本例应返回退出码 2，而不是 0：它会正确发现 `significant`、`novel`、
`robust` 等 claim-strength/scope marker 被删除。只有结合上面的作者确认人工复核后，才可接受；
脚本不能替作者判断这些词是不是实际 claim。

错误示范：不要把本例改成“the gain arises because small datasets overfit”，因为原文没有提供
overfitting 分析；不要把 `remains within 0.5 points` 改成 `matches`，因为没有等价阈值或区间。
