# Bias:CHAT-GNN · 偏差校正

[配置索引](README.md) · [同类比较](group-bias.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干是否在不同单靶上重复出现相似的逐基因偏差？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 的 CHAT-GNN 版本。 |
| 模块与开关 | 图分支在仅差一个靶点的条件间传播信息。共享训练残差。固定全量加回。 |
| 改动位置与计算 | F 表示该主干预测。以同批训练对照为参照，逐基因计算可见单靶训练效应减预测，再对单靶与批次等权平均为 d。所有批次使用同一个 d。 |
| 计算式或目标 | ŷ = F + d |
| 训练、校准与选点 | 取训练残差均值，不重新训练或按验证集选择校正量。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN |
| 灵感与出处 | 逐通道邻居加权借鉴 [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)。共享偏差为本项目的简化对照，动机来自去掉基因标识后的消融。 |
| 设计性质 | 偏差校正对照，检验仅共享逐基因偏差的收益。 |

**相关配置**　[CHAT-GNN](CHAT-GNN.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN](CHAT-GNN.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.699583 | 0.261308 | 0.914144 | 0.716038 | +0.024628 | +0.016321 |
| GSE90063 · 全测 | 0.650287 | 0.405207 | 0.895270 | 0.654742 | +0.025091 | +0.024980 |
| GSE211862 · 零测 | 0.635992 | 0.229317 | 0.814478 | 0.352268 | −0.011056 | −0.004205 |
| GSE211862 · 全测 | 0.804787 | 0.672072 | 0.937103 | 0.694646 | −0.000495 | +0.000379 |
| **四项等权平均** | **0.697662** | **0.391976** | **0.890249** | **0.604424** | **+0.009542** | **+0.009369** |

与 [CHAT-GNN](CHAT-GNN.md) 逐方向比较，在 48 个方向中，31 个更高、17 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[bias_six/controls.py](../implementation/bias_six-controls.md) · [gene_bias/freeze.py](../implementation/gene_bias-freeze.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Bias:CHAT-GNN` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
