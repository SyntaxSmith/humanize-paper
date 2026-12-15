# 行为案例

这些合成案例检查具体决策错误，不衡量总体写作质量、审稿得分或录用概率。它们与 invariant
checker 的单元测试分开；没有运行模型时，只能说案例已建立。

## 运行

每个 `cases/*.md` 使用一个无历史的新会话，提供仓库中 `humanize-paper/SKILL.md` 的路径、该
案例和它明确引用的素材。允许按 skill 路由读取参考文件；不提供其他案例、`rubrics.md`、已有
输出或本轮修改理由。评估期间不改仓库文件。

可用提示：

> 使用 /path/to/repo/humanize-paper/SKILL.md，完成 /path/to/repo/evals/cases/CASE.md
> 中的用户请求。只读取该案例、其引用素材和 skill 需要的参考文件，不读其他 eval 文件。
> 返回请求的文字结果，不修改文件；不要另派代理。

`figure` 案例需能实际查看 PNG；不能查看时记为部分完成，不按完整图文核对通过。
`fixtures/figure/build_figure.py` 可用安装了 matplotlib 的 Python 重建合成图与图注。
图注及其生成源故意保留 panel/误差棒错误，供案例发现；它们不是正确写作示例。

```bash
uv run --with matplotlib python evals/fixtures/figure/build_figure.py
```

完成后由评估者读取 `rubrics.md`，按语义判断，不匹配固定措辞。保留输出或明确标注的摘录、
实际工具行为、执行日期及模型身份（若运行时提供）。不向测试代理追加答案提示；失败时先判断
是指令、材料还是执行能力问题，再决定是否改 skill。只重跑受影响案例，不追逐总分。

记录见 `results/`。单次合成案例通过，只说明该次执行满足具体条件；不证明跨模型、跨客户端
或真实整稿编辑可靠性。

案例与素材为本仓库新写。评估方式参考
[Nature-Paper-Skills 的行为评估](https://github.com/Boom5426/Nature-Paper-Skills/blob/6ff6c50f5e44b83ba5185da52b3a33cd7c601b5e/evals/README.md)，
将输入与评分依据分开，避免把脚本通过误报为写作行为通过。
