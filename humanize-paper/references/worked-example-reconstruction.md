# 完整 manuscript 论证重建示例

本例演示 `manuscript + reconstructive + locked`。任务没有提供作者预写的 thesis，也没有独立 evidence
pack。所有重构只能使用原稿已有事实；允许跨 section 移动、拆分和合并，允许修复原稿错误的表面
并列/递进/因果关系，不允许改变结果、scope 或 claim 强度。

示例使用虚构的自适应显微成像系统，教学目标是展示通用变换算子，不是要求所有论文都使用两个
案例、固定 baseline 或相同 section 结构。

## 1. 混乱原稿的素材

原稿包含以下事实：

- 系统 `FocusLoop` 包含 acquisition planner、hardware scheduler 和 command validator；
- 固定 raster scanning 在稀有细胞样本中平均覆盖率为 61%，FocusLoop 为 87%；
- 两种方法使用相同的 20 min acquisition budget 和同一显微镜；
- 在光漂白敏感样本中，FocusLoop 将 illumination time 降低 38%，同时保留 92% 的 reference event
  count；
- planner 根据前 5 min 的观测改变后续视野，并生成后续 acquisition commands；
- 显微镜只接受文档规定范围内的 stage、focus 和 illumination commands，原稿明确指出动态生成的
  命令在执行前必须验证；
- planner-disabled baseline 使用相同 scheduler 和 validator，但保持预设视野顺序，覆盖率为 66%；
- command validator 在 500 个构造的越界命令中拒绝全部命令；
- 一个高运动性样本中，FocusLoop 的 event recall 从 0.84 降至 0.63；
- 所有数字、条件和实验均已存在于原稿。

### 原 Abstract 的结构

```text
背景：自动化显微镜近年来发展迅速。
方法：FocusLoop 包含 planner、scheduler、validator 三个模块。
测试：我们测试了两个数据集、一个 ablation 和 500 条越界命令。
结论：该框架 robust、comprehensive，并展示 broad potential。
```

### 原 Introduction 的结构

```text
P1：显微镜和 AI 很重要。
P2：逐篇罗列六个自动成像系统。
P3：列出 FocusLoop 三个模块。
P4：说明固定扫描可能把预算花在无事件区域。
P5：说明动态生成的命令必须满足显微镜的 stage、focus 和 illumination 范围。
P6：列出四项贡献。
```

真实 obstacle 在组件之后才出现。

### 原 Methods 的结构

```text
创建工作目录
→ 初始化硬件
→ 运行 validator
→ scheduler 提交命令
→ planner 读取帧
→ 每 5 min 更新一次视野
```

Methods 按代码和执行时间线展开，没有说明 planner、scheduler 和 validator 分别回应什么要求。

### 原 Results 的结构

```text
SRC-R1：500 条越界命令测试
SRC-R2：稀有细胞实验，包含大量显微镜设置
SRC-R3：光漂白实验
SRC-R4：planner-disabled baseline
SRC-R5：高运动性样本失败
```

实现验证先于科学问题。原稿把两个 use case、planner comparison 和 validator test 写成四个并列
“benchmark”。高运动性失败只在最后一句写成 future work。

### 原 Discussion 的结构

```text
再次列出 planner、scheduler、validator
→ 重复四个实验数字
→ 声称系统改变了 autonomous microscopy
→ 用通用 limitation 清单结束
```

## 2. Reverse outline 诊断

| Span | 当前功能 | 主要问题 |
|---|---|---|
| SRC-A1 | 列系统组件 | 没有 scientific problem |
| SRC-I2 | 罗列 prior systems | 没有按未满足能力组织 |
| SRC-I3 | 列三个模块 | Design 先于 requirement |
| SRC-I4 | 描述固定扫描可能浪费预算 | Adaptive-planning obstacle 出现太晚 |
| SRC-I5 | 说明动态命令必须满足硬件范围 | Bounded-execution obstacle 与对应 design 分离 |
| SRC-M1–M6 | 按运行时间线写实现 | 概念依赖被代码顺序替代 |
| SRC-R1 | Validator 测试 | 工程可靠性抢在主科学证据之前 |
| SRC-R2 | 稀有细胞覆盖率 | 主科学结果混入 DET-2 配方 |
| SRC-R3 | 光漂白结果 | 第二个科学 use case，与 SRC-R2 并列 |
| SRC-R4 | Planner-disabled baseline | 实际回答 adaptive planning 的价值，不是第三个 use case |
| SRC-R5 | 高运动性失败 | 改变适用范围，不能只作为 future work |
| SRC-D1 | 复述模块和结果 | 没有综合建立什么认识 |

### Content inventory 样例

| Source span | Proposition / role | Evidence anchor | Scope / modality | Detail class |
|---|---|---|---|---|
| SRC-I3 | Planner、scheduler、validator 三个组件；method inventory | Introduction + Methods 定义 | 只说明系统结构，不证明有效 | DET-0/DET-1 |
| SRC-I4 | 固定 raster scan 可能在无事件区域消耗预算；problem | Introduction 原句 | 当前样本与固定预算；`may` 保留 | DET-0 |
| SRC-I5 | 动态命令执行前必须满足硬件范围；execution constraint | Introduction + hardware specification | Stage/focus/illumination commands；直接要求 | DET-0/DET-1 |
| SRC-R2 | FocusLoop 87% vs raster 61%；主比较 | Fig. 2a，20 min matched budget | 稀有细胞样本；直接观察 | DET-1 |
| SRC-R3 | Illumination 降低 38%，保留 92% reference event count；互补 use case | Fig. 3 | 光漂白敏感样本；直接观察 | DET-1 |
| SRC-R4 | Planner-disabled baseline 为 66%；control | Fig. 2b，共享 scheduler/validator | 同一任务与预算；直接观察 | DET-1 |
| SRC-R1 | Validator 拒绝 500/500 越界命令；工程验证 | Table S2 | 构造命令集；不能外推所有硬件错误 | DET-1/DET-2 |
| SRC-R5 | High-motion recall 0.84→0.63；boundary | Fig. 4 | 单一 high-motion 样本；直接观察 | DET-1 |

Inventory 中的 `DET-*` 表示细节层级；argument node 使用 `OBS/REQ/DEC/EV`，source span 使用
`SRC-*`，三者不能共用命名空间。

## 3. Thesis candidates

### Candidate A：组件完整性

> FocusLoop integrates planning, scheduling, and validation in one microscopy system.

支持：SRC-A1、SRC-I3、SRC-M1–M6、SRC-R1。

问题：只能说明系统结构，不能解释为什么两个科学实验和 planner-disabled comparison 必要，也不能
解释 61%→87% 是全文最重要的结果。

### Candidate B：自适应采集提高有限预算的科学利用率

> Adapting the acquisition plan to observations can allocate a fixed imaging budget more effectively than a
> predetermined scan, while command validation separates adaptive decisions from hardware execution.

支持：SRC-I4、SRC-I5、SRC-R2、SRC-R3、SRC-R4、SRC-R1。

边界：SRC-R5 表明该结论尚未覆盖高运动性样本。

选择 B，因为它：

- 从可观察的预算浪费问题推出 planner requirement；
- 解释 planner-disabled comparison 为什么必要；
- 让 validator 成为执行边界，而不是 headline；
- 同时容纳两个 use case 和明确 boundary；
- 不需要原稿外机制。

## 4. Motivation chain

```text
Branch A：adaptive planning
OBS-1：固定 raster scan 可能在无事件区域消耗有限 acquisition budget
→ consequence：稀有事件可能在预算耗尽前仍未被覆盖
→ insufficiency：预设扫描不能利用当前样本已经产生的观测改变后续采集
→ REQ-1：系统需要根据在线观测调整 acquisition plan
→ DEC-1：planner 每 5 min 根据已有帧更新视野
→ Q-1：在相同预算下，自适应计划是否提高科学覆盖？
→ Q-2：收益是否来自 planner，而不仅是 scheduler/validator？

Branch B：bounded execution
KNOWN-1：planner 生成后续 acquisition commands，显微镜只接受规定范围内的命令
→ REQ-2：动态命令在执行前必须通过 hardware-range validation
→ DEC-2：validator 拒绝越界动作，scheduler 只执行已验证命令
→ Q-3：执行边界是否能拒绝已知无效命令？
```

两条 branch 在上位系统目标下并列，REQ-2 不是由 REQ-1 推出，DEC-1 也不响应 REQ-2。OBS-1、
KNOWN-1、REQ-1 和 REQ-2 分别锚定 SRC-I4、SRC-I5；“稀有事件可能在预算耗尽前仍未被覆盖”是
由 SRC-I4 + SRC-R2 支持并保留 `may` 的 inferred bridge。各 edge 的 anchor 和 status 在 argument
graph 记录。这里没有补写“planner 学到细胞迁移机制”，因为原稿没有对应分析。

## 5. Argument graph 摘要

```text
OBS-1 fixed scans may spend budget in empty regions
  └─motivates→ REQ-1 acquisition must adapt to observations
      └─implemented_by→ DEC-1 planner updates fields after 5 min
          ├─tested_by→ EV-1 rare-cell coverage: 61% vs 87%, same 20 min budget
          ├─tested_by→ EV-2 38% less illumination, 92% event count
          └─qualified_by→ BND-1 high-motion recall: 0.84 → 0.63

ALT-1 gains may come from scheduler/validator rather than adaptive planning
  └─tested_by→ CTRL-1 planner-disabled baseline: 66%
      └─supports→ TH-1 adaptive planning adds value beyond shared execution stack

KNOWN-1 dynamic plans produce commands constrained by documented hardware ranges
  └─motivates→ REQ-2 dynamic commands require validation before execution
      └─implemented_by→ DEC-2 validator + scheduler
          └─tested_by→ EV-3 rejects 500/500 constructed out-of-range commands
```

关键关系的追踪示例（只展开有争议或易随移动丢失的关系，不要求逐边填表）：

| Source → target | Relation | Anchor spans | Maximum strength | Status |
|---|---|---|---|---|
| OBS-1 → REQ-1 | motivates | SRC-I4 | 固定扫描可能浪费预算，且预设计划不能响应在线观察，因而提出 adaptive requirement | supported |
| KNOWN-1 → REQ-2 | motivates | SRC-I5 + hardware specification | 动态命令必须在执行前满足已定义硬件范围 | supported |
| EV-1 → TH-1 | supports | SRC-R2 + Fig. 2a | 相同预算和当前样本下的覆盖率改善 | supported |
| CTRL-1 → ALT-1 | tests/rules out in tested setting | SRC-R4 + Fig. 2b | 收益未被共享 execution stack 单独复现 | supported |
| DEC-1 → BND-1 | causes | SRC-R3 与 SRC-R5 只有并置，无 timescale 分析 | 不得建立因果 | unsupported |

最后一行必须保留为 unsupported，不能为了让故事顺畅写成“5 min 更新导致 high-motion failure”。

### 关系判定

- EV-1 和 EV-2 是两个并列 scientific use case，独立支持同一上位 thesis；EV-2 不是由 EV-1 推出。
- CTRL-1 是针对 ALT-1 的 control/comparison，不是第三个 use case。
- EV-3 是 engineering reliability evidence，不能与 EV-1/EV-2 等权概括为 scientific performance。
- BND-1 是 scope boundary，限制高运动性样本，不能移入 SI。
- “先做 validator test，后做 rare-cell test”只是执行时间，不构成论证递进。

## 6. 证据层级与技术细节路由

| 内容 | 层级 | 目标位置 | 理由 |
|---|---|---|---|
| 61% vs 87%，相同 20 min 预算 | 主科学证据 | Abstract + Results | 直接回答 headline question |
| 38% illumination reduction，92% event count | 主科学证据 | Results | 第二个互补 use case |
| Planner-disabled 66% | 方法价值/control | 紧随主要覆盖结果 | 排除 shared execution stack 解释 |
| 500/500 越界命令拒绝 | 工程可靠性 | Methods/可靠性小节 | 验证执行边界，不证明科学收益 |
| 高运动性 recall 0.84→0.63 | Boundary | Results + Discussion | 改变适用范围 |
| 显微镜曝光、物镜和相机完整配方 | DET-2 复现细节 | Methods/SI | 不参与主论证 |
| 工作目录和内部 command ID | DET-3 运行残留 | 删除 | 无科学或复现功能 |

## 7. Section contracts

| Section | Reader question | Entry knowledge | Required nodes | Exit belief | Details allowed here | Routed details |
|---|---|---|---|---|---|---|
| Abstract | 固定扫描的哪项限制需要自适应系统？ | 读者知道显微成像预算有限 | OBS-1, REQ-1, TH-1, EV-1, BND-1 | 在线调整计划能改善固定预算利用，但 high-motion transfer 未建立 | 核心设计原则、61%/87%、代表性 boundary | 完整模块目录和 500-command 测试移出 |
| Introduction | 为什么现有固定自动化不足？ | 知道 headline problem，不知道 design requirement | OBS-1, REQ-1, REQ-2 | 需要 adaptive planning 和 bounded execution | scientific consequence、prior capability、两项 requirement | 低层接口与协议进入 Methods |
| Methods | 两项 requirement 如何实现？ | 接受 REQ-1/REQ-2 | DEC-1, DEC-2 | Planner 决策与 validator/scheduler 执行职责分离，协议可复现 | 5 min update、角色边界、核心 acquisition protocol | 完整曝光和相机配方进入 SI |
| Results 1 | 自适应采集是否改善科学任务？ | 知道方法角色 | EV-1, CTRL-1, EV-2 | 两个 use case 改善，planner comparison 支持额外价值 | matched budget、覆盖率、illumination、event count、control | 运行目录和 command ID 删除 |
| Reliability | 执行边界是否按定义工作？ | 知道 REQ-2 | EV-3 | 500 条构造越界命令全部被拒绝 | constructed-command scope 和 500/500 结果 | 不将其概括为 scientific performance |
| Discussion | 这些结果共同建立什么，又不覆盖什么？ | 已接受主结果和 control | TH-1, BND-1 | 在线适应改善有限预算利用，但高运动性样本仍是明确边界 | 跨实验解释、control 含义、high-motion scope | 不复述组件和全部数字 |

## 8. Target outline

```text
Abstract
  1. 固定采集预算与预设扫描之间的矛盾
  2. FocusLoop 的核心设计：观察驱动计划 + 受约束执行
  3. 稀有细胞主结果和光漂白互补结果
  4. 高运动性边界

Introduction
  1. 有限 acquisition budget 的科学后果
  2. 固定扫描为什么无法利用在线观测
  3. Related work 按 fixed automation / adaptive acquisition / command safety 分类
  4. 两个 design requirements
  5. 本文评价问题

Methods
  1. Conceptual separation of planning and execution
  2. Planner update rule
  3. Validator and scheduler
  4. Acquisition protocols and reproducibility details

Results
  1. Rare-cell coverage under matched budget
  2. Planner-disabled comparison，排除 shared-stack alternative
  3. Photobleaching-sensitive use case
  4. High-motion boundary
  5. Command-boundary reliability，简洁呈现或路由到 Methods/SI

Discussion
  1. Adaptive planning rather than component integration explains the scientific value
  2. Two use cases support different aspects of budget allocation
  3. Validator enables bounded execution but is not evidence of scientific performance
  4. High-motion samples remain outside demonstrated scope
```

### Source-to-target map 样例

| Source span | Current role/location | Target role/location | Operation | Relation basis | Anchors to preserve |
|---|---|---|---|---|---|
| SRC-I4 | Intro P4，晚出现的 obstacle | Intro P1，motivation 起点 | move + expand bridge | OBS-1 motivates REQ-1 | 原 citation 不扩大到 adaptive method claim |
| SRC-I5 | Intro P5，孤立 hardware constraint | Intro design requirement + Methods boundary | split + move | KNOWN-1 motivates REQ-2 | Hardware range 与“执行前验证”的原 scope 保持 |
| SRC-I3 | Intro P3，模块清单 | Methods overview，DEC-1/DEC-2 | split + move | 两个组件组分别实现 REQ-1/REQ-2 | 组件正式名称保持 |
| SRC-R2 | Results R2，主结果混入配方 | Results 1 headline | split + keep | EV-1 supports TH-1 | Fig. 2a、20 min budget、61%/87% |
| SRC-R4 | Results R4，孤立 baseline | 紧随 SRC-R2 | move | CTRL-1 tests ALT-1 | Fig. 2b、66%、shared scheduler/validator |
| SRC-R1 | Results 开头，工程验证 | Reliability/Methods | move + compress | EV-3 tests REQ-2 execution boundary | Table S2、500/500、constructed-command scope |
| SRC-R5 | Results 尾句 future work | Results boundary + Discussion | split + reframe | BND-1 qualifies TH-1 | Fig. 4、0.84/0.63、single-sample scope |

## 9. 代表性改写

### Before：组件先于问题

> FocusLoop consists of an acquisition planner, a hardware scheduler, and a command validator. The planner
> updates the scan every 5 min, the scheduler sends commands to the microscope, and the validator checks the
> command range. We evaluated the comprehensive system in four experiments.

### After：问题推出设计要求

> A predetermined raster scan can spend the acquisition budget without using observations from the current
> sample to redirect later measurements. An adaptive plan also generates new commands that must remain within
> the microscope's documented stage, focus, and illumination ranges. FocusLoop therefore separates two
> requirements: the acquisition plan must adapt to incoming images, while changes to that plan must remain
> within the command limits. The planner updates the selected fields every 5 min. The validator checks the
> resulting commands against the documented ranges before the scheduler sends them to the microscope.

为什么允许：

- 保留固定扫描“可能浪费预算”的 modality；5 min 更新和命令边界都来自原稿；
- 将 obstacle 前置并把三个组件改写为两个 design requirements；
- 四项实验的概览仍在评价段，未在引言提前列清单。涉及 broad potential、robust 或
  “改变了 autonomous microscopy”的实质主张，仍须在 `locked` 下保留并报告证据缺口。

### Before：错误并列

> We first tested 500 invalid commands. We next imaged rare cells and then performed the photobleaching
> experiment. Finally, we disabled the planner.

### After：按证据功能组织

> With the same microscope and a 20 min acquisition budget, mean rare-cell coverage was 61% for raster
> scanning and 87% for FocusLoop. With the planner disabled but the scheduler and validator retained,
> coverage was 66%: the shared execution stack alone did not reproduce the full gain. In the
> photobleaching-sensitive sample, adaptive acquisition reduced illumination time by 38% while retaining
> 92% of the reference event count.

为什么允许：

- 先报告 headline evidence；
- Planner-disabled comparison 紧邻它针对的 alternative；
- 两个 use case 保持并列，不写前者导致后者；
- `did not reproduce the full gain` 保留 66% 与 61% 的区别，不暗示去掉 planner 后毫无增益；
- Validator 的 500 条测试不再占据科学 Results 开头。

### Before：失败被写成 future work

> The method also achieved 0.63 recall on the high-motion sample, a setting we leave for future work.

### After：明确边界

> Event recall fell from 0.84 to 0.63 in the high-motion sample. The present evaluation therefore does not
> establish that the same acquisition policy transfers to high-motion specimens. We leave this setting for future work.

为什么允许：

- 保留 0.84→0.63；
- 将 negative result 绑定到它直接限制的 high-motion transfer scope；
- 不把 5 min update interval 与失败建立原稿没有提供的机制或阈值关系。

错误示范：不要写 `specimens whose motion exceeds the planner's update interval`，除非原稿明确测量了
motion timescale，并建立了它与 update interval 的对应关系。

## 10. 变换算子，而非固定模板

本例要学习的是：

1. 从“系统有什么”转向“现有判断为什么不足，因此方法必须满足什么”；
2. 从 execution timeline 转向 reader-belief dependency；
3. 区分 scientific use case、method-value comparison、engineering validation 和 boundary；
4. 让失败结果推动下一判断或限制 scope；
5. 先确定关系，再写连接词；
6. 技术细节按 scientific role 路由。

不要学习以下表面模板：

- 每篇论文必须有两个 use case；
- 每篇论文必须比较 fixed 与 adaptive 方法；
- 工程验证一定进入 SI；
- Results 必须固定为四个小节；
- 每段必须写“问题 → 方法 → 结果 → 意义”四句。

迁移到其他类型时，应保留关系原则，改变 reader-belief path。例如理论稿可以是 assumption → lemma
→ theorem → counterexample；观察性稿可以是 observation → competing explanations → sensitivity
analysis → bounded interpretation；实验科学稿可以是 question → intervention → measurement → control
→ mechanism/boundary。
