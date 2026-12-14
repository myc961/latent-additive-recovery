# Anchor · 差分校正

[配置索引](README.md) · [同类比较](group-precision.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　不同搭档和不同样本量会带来噪声，加入差分估计能否提高预测准确性？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | F 主干、B 共享偏差校正、A 全部可见非对照条件的等权均值。不加入差分。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | A 包含可见查询单靶。在单靶验证集上校准各候选的组合。 |
| 计算式或目标 | ŷ = 凸组合(F, B, A，全测加 S) |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 项目设计，基于可见条件均值和同批差分构建候选。借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 锚点对照，保留主干和可见条件均值。 |

**相关配置**　[ScaledBias:Base](ScaledBias-Base.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [ScaledBias:Base](ScaledBias-Base.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.692498 | 0.207991 | 0.918823 | 0.729965 | +0.017543 | +0.002985 |
| GSE90063 · 全测 | 0.654335 | 0.409717 | 0.896520 | 0.665064 | +0.029138 | +0.003729 |
| GSE211862 · 零测 | 0.644292 | 0.342746 | 0.812356 | 0.392716 | −0.002756 | −0.002568 |
| GSE211862 · 全测 | 0.809210 | 0.679737 | 0.938623 | 0.701916 | +0.003928 | +0.001983 |
| **四项等权平均** | **0.700084** | **0.410048** | **0.891581** | **0.622415** | **+0.011963** | **+0.001532** |

与 [ScaledBias:Base](ScaledBias-Base.md) 逐方向比较，在 48 个方向中，24 个更高、19 个更低、5 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[precision/freeze.py](../implementation/precision-freeze.md) · [precision/score.py](../implementation/precision-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Anchor` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
