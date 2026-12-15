# Humanize Paper

[English](README.md) | [简体中文](README.zh-CN.md)

`humanize-paper` 用于评估与修改中英文学术论文。可以提供一个段落、小节或完整稿件。它先判断写作质量，保留已经成立的表达与结构。“需不需要改”不构成编辑授权；材料决定能判断什么，用户要求决定可以修改什么。

如果输入只是一段或一节，它会留在局部，不会凭局部材料推断全文 thesis。它主要处理重复句架、机械连接词、空洞强调、过度防御、术语漂移和不符合研究社区习惯的表达。中文稿件还有一组单独的 pattern：反复出现的否定—对照句、工整排比、抽象名词堆叠、填充短语和习惯性使用 `——`。

如果输入是一篇基本完整的稿件，它还会检查另一类问题：动机是否出现在方案之前，设计选择是否回应了明确需求，control 是否紧邻它要检验的替代解释，结果顺序是否服务于论文主张，而不是照搬实验执行时间。确有问题时，它可以移动或压缩内容；结构本来正确时，它不会为了留下修改痕迹而重排全文。

无论走哪条路径，默认规则都是不改变论文已经知道的事情。事实、否定、modality、scope、比较方向、聚合口径、数字、公式、引用、数据集名、模型名和正式术语都受到保护。`may improve` 不能因为改写而变成 `improves`，`within 0.5 points` 也不能只因为后者更利落就写成 `matches`。

## 改到什么程度

不必手动选模式。先用能解决问题的最轻路径，遇到跨段依赖再深入：

- **Light**：修正具体问题，写得好就保留。即使拿到全文，也可以只做局部润色。
- **Standard**：理清某处论证、比较或读者缺少的前提，把结果放回它要回答的问题附近。
- **Deep**：当多节相互牵连时，追踪主张、支持证据和边界，确认结构缺陷后再重排。

分析深度不改变权限。默认自然润色、锁定科学主张。可以指定喜欢的样段，也可以直接用原稿中写得好的同类段落作参照。沿用作者的提问方式、人称和有意重复，不把样段里的事实或结论移植过来。

## 它会留意的具体问题

语言层会检查常见的 AI 写作 pattern，但不会把词表当检测器。一次 `Moreover` 或一个破折号本身不是问题；同一种形状反复出现、没有实际功能，或者与证据不匹配，才值得修改。

例如：

- `delve`、`pivotal`、`it is worth noting`、`plays a crucial role` 等高频套话；
- 每段都套用同一种“问题—方法—优点—总结”结构；
- “another key challenge” 式段首和 “taken together” 式自动收尾；
- 空载的 `not merely ... but ...`、装饰性比喻和宣传性形容词；
- 没有真实 scope 功能的 “we do not claim” 或 “our goal is merely”；
- 在直接结果外连续叠加 `seem`、`suggest` 和 `may`；
- `run_v3_final`、`config_A2`、checkpoint 名称、W&B/Slurm ID、机器名和绝对路径；
- 把项目开发史或实验队列直接写成论文结构；
- 只表示歉意，却没有说明哪个 claim 在什么条件下受限的 limitation 模板。

内部代号不会被凭空改名。如果现有文件无法说明 `config_A2` 与 `config_A3` 分别代表什么，skill 会把 artifact identity 留给作者确认，不会擅自合并两个实验条件。

## 三种输入

**段落或小节。** 获准编辑时默认做局部、语义保持的修改，不从局部材料推断全文结构。

**完整稿件。** 在相应范围获得授权后可重建论证，但先诊断现状；只有找到具体结构缺陷时才跨段或跨节修改。

**局部或完整稿加证据。** 表格、定理、结果摘要或原始记录可以支持明确授权的 claim 纠错。局部修正只需相关原文、证据与授权，不要求全文 thesis 或审计；其他主张继续锁定。

必要澄清贴近受限定的主张，不在每个结果之后重复免责声明。证明与附录保留推导、复现所需细节；定理假设之外的正向观察仍作为观察保留，而非理论保证。复检针对受影响内容及其直接依赖，不自动重审全文。

## 同时优化自然文风与 AI 审稿表现

明确要求 `review-aware`、AI 审稿优化或修辞层面的 reward hack，即可在去除模板腔的同时，更有利地呈现已有成果。优先处理定量比较、具体新颖性、贡献可见度和证据范围内的直接表达，不堆高级词、营销句或重复免责声明。

这类编辑请求默认授权有证据的 claim 校准，除非你明确锁定主张强度。稿件已有的表格、定理和结果记录即可提供锚点，待改 claim 不能自证。缺少证据的地方保留原主张，仍可改善呈现；只询问策略不构成稿件编辑授权。

实际区别是：突出已有比较可以保持 claim 不变；把 `may reduce` 改成 `reduces` 则需要直接证据与校准授权。两者都保留实质负面结果、不确定性和比较条件。

策略参考 [Li et al., arXiv:2608.08975](https://arxiv.org/abs/2608.08975) 对 AI 审稿修辞敏感性的研究。本 skill 尚未验证提分效果，不自动调用 reviewer，也不循环改到涨分；用户要求评分比较时，只报告相应 reviewer 和协议下的实际观察。

```text
使用 $humanize-paper，以 review-aware 目标优化这篇稿件：去除 AI 模板感，同时优化 AI 审稿表现。突出已有证据和新颖性，在结果支持时校准主张强度，保留科学发现、比较条件与实质限制。
```

如果只希望优化呈现，可补充：“锁定 claim 强度、modality 和 scope。”

## 边界

这个 skill 不是 AI 检测器，不输出 AI 概率，也不以绕过检测器为目标。它不会故意插入错误，不会编造引用、实验或个人经历，也不会把缺少证据的 claim 写得更有把握。

## 安装

```bash
git clone https://github.com/SyntaxSmith/humanize-paper.git ~/.codex/humanize-paper
mkdir -p ~/.codex/skills
ln -s ~/.codex/humanize-paper/humanize-paper ~/.codex/skills/humanize-paper
```

链接目标是仓库内的 `humanize-paper` 目录，不是仓库根。上例适用于 Codex；直接安装到其他客户端时，可将同一目录链接到 Claude Code 的 `~/.claude/skills/`、Pi 的 `~/.pi/agent/skills/` 或 Antigravity CLI 的 `~/.gemini/config/skills/`。若已有共享路径或手动调用入口，不要重复安装或覆盖原配置。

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

启用自动发现时，Codex 也可以根据“humanize paper”“rebuild the narrative”“improve the logic”“去 AI 味”等学术写作请求选择本 skill。默认提示只请求评估，不授权修改主张。若本地配置为仅手动调用，请明确点名。

## 包含的工具

- [`SKILL.md`](humanize-paper/SKILL.md)：工作流、权限、停止条件与输出契约。
- [`human-voice.md`](humanize-paper/references/human-voice.md)：从作者自己的稿件校准文风。
- [`rewrite-rules.md`](humanize-paper/references/rewrite-rules.md)：安全改法、所需证据与错误对照。
- [`signal-catalog.md`](humanize-paper/references/signal-catalog.md)：按需查阅的诊断线索。
- [`community-lexicon.md`](humanize-paper/references/community-lexicon.md)：社区术语、内部工件命名和中文写作 pattern。
- [`manuscript-reconstruction.md`](humanize-paper/references/manuscript-reconstruction.md)：完整稿件路径。
- [`figure-text-consistency.md`](humanize-paper/references/figure-text-consistency.md)：当前 panel、图注、Results 及自动生成图注的源文件核对。
- [`review-aware.md`](humanize-paper/references/review-aware.md)：面向 AI 审稿的证据修辞优化、实例与可选评分比较。
- [`diagnose.py`](humanize-paper/scripts/diagnose.py)：只定位候选、不输出 AI 分数的标准库脚本。
- [`verify_invariants.py`](humanize-paper/scripts/verify_invariants.py)：检查受保护 span 和语义风险标记是否发生变化。

运行测试：

```bash
python3 -m unittest discover -s humanize-paper/scripts -p 'test_*.py'
```

检查器能发现受保护内容的变化，不能验证它们的关系。“A 78%、B 72%”与“A 72%、B 78%”保留了同一组数字。复核时要检查数值归属、限定词范围和引用支持的命题。风险词规则面向英文，中文的否定与不确定性要直接对照原文。

[行为案例](evals/README.md) 覆盖上述判断、作者声音、图文对应、定理边界与短稿重构。输入与评分依据分开，可对照无 skill、升级前与新版。脚本测试通过不能证明写作质量。

## 许可证

[MIT](LICENSE)
