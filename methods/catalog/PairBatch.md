# PairBatch · 零剂量校正

[配置索引](README.md) · [同类比较](group-anchor.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　单靶预测是否带有与零剂量重建相同的系统偏移？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 同批训练对照输入单靶和零剂量两次。每个捕获批次单独估计比例。 |
| 改动位置与计算 | F₀ 为零剂量解码均值减实测训练对照均值。在同批单靶预测效应中扣去其相应份额。只有一个批次时与 PairGlobal 相同。 |
| 计算式或目标 | ŷ = FA − α批·F₀ |
| 训练、校准与选点 | 最小化可见单靶验证 MSE，缩放限制在 [0,1]，分母不高于 10⁻²⁰ 时取 0。 |
| [文献来源](../origins.md) | 项目设计 · 该项未单列新的外部依据 |
| 灵感与出处 | 项目设计，参考配对相减的方差恒等式。零剂量偏移可能有偏，不能假设校正必然降低误差。 |
| 设计性质 | 按批次拟合的消融对照。 |

**相关配置**　[PairGlobal](PairGlobal.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [PairGlobal](PairGlobal.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.672746 | 0.165139 | 0.915545 | 0.721486 | −0.002209 | −0.000652 |
| GSE90063 · 全测 | 0.624817 | 0.370139 | 0.897141 | 0.632688 | −0.000380 | −0.000404 |
| GSE211862 · 零测 | 0.651334 | 0.378552 | 0.807528 | 0.402019 | +0.004286 | +0.000000 |
| GSE211862 · 全测 | 0.805512 | 0.675266 | 0.933661 | 0.698349 | +0.000230 | +0.000000 |
| **四项等权平均** | **0.688602** | **0.397274** | **0.888469** | **0.613635** | **+0.000482** | **−0.000264** |

与 [PairGlobal](PairGlobal.md) 逐方向比较，在 48 个方向中，4 个更高、20 个更低、24 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[paired_anchor/freeze.py](../implementation/paired_anchor-freeze.md) · [paired_anchor/score.py](../implementation/paired_anchor-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `PairBatch` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
