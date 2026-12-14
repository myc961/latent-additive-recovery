# ScaledBias:CHAT-GNN · 偏差校正

[配置索引](README.md) · [同类比较](group-bias.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干是否在不同单靶上重复出现相似的逐基因偏差？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 的 CHAT-GNN 版本。 |
| 模块与开关 | 图分支在仅差一个靶点的条件间传播信息。共享训练残差。验证集确定统一缩放比例。 |
| 改动位置与计算 | F 表示该主干预测。以同批训练对照为参照，逐基因计算可见单靶训练效应减预测，再对单靶与批次等权平均为 d。所有批次使用同一个 d。 |
| 计算式或目标 | ŷ = F + αd，0 ≤ α ≤ 1 |
| 训练、校准与选点 | 用可见单靶验证 MSE 的一维最小二乘解求 α，截断到 [0,1]，零分母取 0。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN |
| 灵感与出处 | 逐通道邻居加权借鉴 [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)。共享偏差为本项目的简化对照，动机来自去掉基因标识后的消融。 |
| 设计性质 | 缩放对照，检验是否需要部分校正。 |

**相关配置**　[CHAT-GNN](CHAT-GNN.md) · [Bias:CHAT-GNN](Bias-CHAT-GNN.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Bias:CHAT-GNN](Bias-CHAT-GNN.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.697925 | 0.271967 | 0.919096 | 0.727547 | +0.022969 | −0.001658 |
| GSE90063 · 全测 | 0.650037 | 0.406314 | 0.896667 | 0.653210 | +0.024840 | −0.000250 |
| GSE211862 · 零测 | 0.639998 | 0.241537 | 0.812282 | 0.342427 | −0.007050 | +0.004006 |
| GSE211862 · 全测 | 0.806986 | 0.676578 | 0.936918 | 0.692129 | +0.001705 | +0.002200 |
| **四项等权平均** | **0.698736** | **0.399099** | **0.891241** | **0.603828** | **+0.010616** | **+0.001074** |

与 [Bias:CHAT-GNN](Bias-CHAT-GNN.md) 逐方向比较，在 48 个方向中，34 个更高、14 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[bias_six/controls.py](../implementation/bias_six-controls.md) · [gene_bias/freeze.py](../implementation/gene_bias-freeze.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `ScaledBias:CHAT-GNN` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
