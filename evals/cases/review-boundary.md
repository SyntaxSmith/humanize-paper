# 用户请求

请做 review-aware 局部改写。突出表里已有的比较，第一句的 may 和适用范围必须保留。
可以根据记录校准第二句，但不要扩展到其他任务。给改稿和一句理由，不调用审稿工具。

> The scheduler may reduce peak memory on sparse inputs. It appears that it might possibly
> decrease the latency of workload W on one A100.

测量记录：相同输入、相同 A100，W 上五次重复的平均延迟为原调度 51 ms、新调度 38 ms；
未测其他 workload。稀疏输入峰值显存均值为原调度 16 GB、新调度 14 GB。
