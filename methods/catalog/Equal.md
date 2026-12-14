# Equal · 差分校正

[配置索引](README.md) · [同类比较](group-precision.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　不同搭档和不同样本量会带来噪声，加入差分估计能否提高预测准确性？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | F 主干、B 共享偏差校正、A 全部可见非对照条件的等权均值。差分等权平均。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 逐批逐基因合并双靶减可见搭档、三靶减互补双靶，得到 D。各可用背景各占一份。 |
| 计算式或目标 | U = D，ŷ = 凸组合(F, B, A, U，全测加 S) |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 项目设计，基于可见条件均值和同批差分构建候选。借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 差分组合对照，保留未收缩的差分。 |

**相关配置**　[Anchor](Anchor.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Anchor](Anchor.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.692346 | 0.210998 | 0.918843 | 0.731547 | +0.017391 | −0.000152 |
| GSE90063 · 全测 | 0.654301 | 0.409771 | 0.896444 | 0.664235 | +0.029104 | −0.000034 |
| GSE211862 · 零测 | 0.649717 | 0.363059 | 0.813827 | 0.399737 | +0.002669 | +0.005426 |
| GSE211862 · 全测 | 0.810137 | 0.682031 | 0.939161 | 0.726202 | +0.004855 | +0.000927 |
| **四项等权平均** | **0.701625** | **0.416465** | **0.892068** | **0.630430** | **+0.013505** | **+0.001542** |

与 [Anchor](Anchor.md) 逐方向比较，在 48 个方向中，20 个更高、18 个更低、10 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[precision/freeze.py](../implementation/precision-freeze.md) · [precision/score.py](../implementation/precision-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Equal` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
