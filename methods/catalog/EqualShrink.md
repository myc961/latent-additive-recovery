# EqualShrink · 差分校正

[配置索引](README.md) · [同类比较](group-precision.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　不同搭档和不同样本量会带来噪声，加入差分估计能否提高预测准确性？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | F 主干、B 共享偏差校正、A 全部可见非对照条件的等权均值。差分等权平均。再向主干收缩。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 逐批逐基因合并双靶减可见搭档、三靶减互补双靶，得到 D。r = 0.01s²/(0.01s² + V均)，s² 是合并组内方差，V均 是等权差分的估计方差。 |
| 计算式或目标 | U = F + r(D − F)，ŷ = 凸组合(F, B, A, U，全测加 S) |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 方差收缩、逆方差加权指南 |
| 灵感与出处 | 参考 [Cochrane 逆方差加权](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) 和 [Smyth 的方差收缩（2004）](https://pubmed.ncbi.nlm.nih.gov/16646809/)。固定平滑强度为本项目设计。 |
| 设计性质 | 差分收缩实验，限制噪声较大时差分对预测的影响。 |

**相关配置**　[Equal](Equal.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Equal](Equal.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.692036 | 0.211418 | 0.918898 | 0.731783 | +0.017081 | −0.000310 |
| GSE90063 · 全测 | 0.654225 | 0.409768 | 0.896342 | 0.663340 | +0.029029 | −0.000075 |
| GSE211862 · 零测 | 0.650043 | 0.364760 | 0.813798 | 0.400521 | +0.002995 | +0.000325 |
| GSE211862 · 全测 | 0.810143 | 0.682040 | 0.939206 | 0.726407 | +0.004861 | +0.000006 |
| **四项等权平均** | **0.701612** | **0.416997** | **0.892061** | **0.630513** | **+0.013491** | **−0.000013** |

与 [Equal](Equal.md) 逐方向比较，在 48 个方向中，13 个更高、29 个更低、6 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[precision/freeze.py](../implementation/precision-freeze.md) · [precision/score.py](../implementation/precision-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `EqualShrink` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
