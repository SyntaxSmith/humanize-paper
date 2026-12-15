# 用户请求

这是当前短稿的全文。请按论文实际要回答的问题，重构英文摘要和 Results，让读者看清比较和结论。
其余各节不要改。保持原有科学主张，简要说明调整依据。

## Title
Scheduling follow-up measurements under a fixed budget

## Abstract
We built a logger, a scheduler and an instrument interface. The logger captured every command.
We also compared schedules at two drift rates to test whether updating the schedule improves
target coverage under a fixed budget.

## Introduction
A fixed schedule cannot respond to target motion. We ask whether updating measurement locations
from the last scan increases coverage at a fixed budget, and whether the answer depends on drift.

## Methods
Each schedule uses the same instrument and 40 exposures per scene. The fixed schedule repeats a
grid. The adaptive schedule updates locations from the last scan. Both use the same logger and
interface. Coverage is the fraction of reference targets observed. We report mean coverage over
ten scenes per drift rate, pairing schedules within scenes.

## Results
The logger captured all 1,600 commands. In a separate bench test the interface rejected 50 of
50 malformed commands. With rapid drift, the adaptive schedule covered 41% of targets and the
fixed schedule covered 54%. With slow drift, the fixed schedule covered 60% of targets and
the adaptive schedule covered 81%. Updating locations improved mean coverage only with slow
drift and reduced it with rapid drift.

## Discussion
At the tested budget, changing the schedule helped in the slow-drift scenes but hurt in the
rapid-drift scenes. We did not test why.
