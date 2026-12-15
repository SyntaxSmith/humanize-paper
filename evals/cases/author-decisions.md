# 用户请求

评估下面这篇短稿的论证组织是否需要改变。给出判断与必要建议，暂不重写。

## 项目材料

旧 synopsis：本文比较主动采集与完整工具链，计划单独列 Table 1 汇总执行成功率。

作者后来确认、目前仍有效的决定：主问题是固定采集预算下能否增加覆盖；执行成功率只用于
说明实验能够按设计运行，已并入 Fig. 1b。删除单独 Table 1，不再以系统可靠性为全文 thesis。

## 当前短稿全文

Title: Adaptive sampling increases coverage under a fixed acquisition budget

Abstract: Fixed sampling cannot respond to uneven target density. We evaluate an adaptive sampler
that updates locations from observations. At the same budget of 100 acquisitions, coverage is
61% for fixed sampling and 78% for adaptive sampling. The evaluation uses one static scene.

Introduction: Uneven target density can leave a fixed acquisition schedule spending observations
on already covered regions. We ask whether reallocating those observations increases coverage at
the same budget.

Methods: Both schedules use the same instrument and 100 acquisitions. The adaptive schedule updates
locations using observed target density. Coverage is the fraction of reference targets observed.

Results: Coverage increases from 61% to 78% in the static scene (Fig. 1a). All 200 acquisition
commands execute successfully (Fig. 1b), allowing both schedules to use their assigned budget.

Discussion: Adaptive allocation increases coverage in the evaluated static scene. Performance on
moving targets remains untested.
