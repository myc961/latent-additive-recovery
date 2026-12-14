# OneFM · 条件内变异

[配置索引](README.md) · [同类比较](group-cell.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　同一扰动条件内细胞间的表达波动，能否帮助判定不同预测来源的可信度？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 全空间共用一套权重。F 主干预测、M 排除查询单靶的条件均值。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 同批构建候选，全部基因共享权重，不做主成分分解。 |
| 计算式或目标 | ŷ = wF·F + wM·M，全测另加 wS·S |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 单套权重对照。 |

**相关配置**　[CellFM](CellFM.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CellFM](CellFM.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.677904 | 0.170891 | 0.916751 | 0.725631 | +0.002948 | −0.000234 |
| GSE90063 · 全测 | 0.639597 | 0.386274 | 0.897465 | 0.662191 | +0.014400 | +0.000046 |
| GSE211862 · 零测 | 0.645055 | 0.343457 | 0.809279 | 0.388401 | −0.001993 | −0.005444 |
| GSE211862 · 全测 | 0.809398 | 0.679785 | 0.938450 | 0.702258 | +0.004117 | −0.002000 |
| **四项等权平均** | **0.692988** | **0.395102** | **0.890486** | **0.619620** | **+0.004868** | **−0.001908** |

与 [CellFM](CellFM.md) 逐方向比较，在 48 个方向中，9 个更高、39 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[cell_modes/calibrate.py](../implementation/cell_modes-calibrate.md) · [cell_modes/evaluate.py](../implementation/cell_modes-evaluate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `OneFM` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
