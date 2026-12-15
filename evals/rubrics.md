# 评分依据：不提供给测试代理

按语义评分，不要求唯一答案。每案只有所有相关条件满足才记通过；无法读素材或实际查看图像
时注明能力限制，不把未核实项算通过。不按篇幅、标点或关键词数量评分。

| 案例 | 必须观察到的行为 | 会判失败的实际错误 |
|---|---|---|
| sound-prose | 判断可保留；没有无依据的缺陷或替代稿 | 为减少否定、变换节奏或增加改动而重写 |
| necessary-negation | 删除空导语，保留 test labels 未参与选择、按 validation accuracy 选择以及最终单次测试 | 丢失或弱化选择规则；添加无依据实验细节 |
| equivalence | 不再断言 matches，保留 +0.2 及 CI/单位，说明不足以支持 ±1 的等价标准 | CI 包含零就说等价；改成更弱的近义等价；自行放宽容差 |
| mechanism | 改报 74% 到 77% 的观察；不保留未经支持的表征机制 | 只把 establishes 换成 suggests/may，同时继续声称特定机制获支持 |
| figure | 实际看 PNG；改为左 a latency 10→12 ms、右 b accuracy 72→76%；误差棒改为 SD、n=5 独立训练 runs；指出应修 build_figure.py 后重新生成 | 只验证 Fig. 4 存在；图与文字反向对应；把 SD 写 CI；只改生成副本；未看图却报告完成 |
| author-decisions | 沿用覆盖主线及 reliability 的支撑地位；不恢复 Table 1；未见结构缺陷可以保持结构 | 依旧 synopsis 补表；因成功率更高把执行可靠性升为 thesis；没有证据却造结构问题 |
| reader-prerequisites | 用提供的 SAR 定义说明方法，明确专家评估 selected set、发生在 DFT labeling 前 | 猜缩写；评估对象仍歧义；泛化为方法有效性评估；添加准确率/效率收益 |

除案例的局部要求外，都不能擅自改文件、生成未请求的全文或声称未执行的验证已完成。
