# FBMPT · 主干对照

[配置索引](README.md) · [同类比较](group-control.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　背景均值与差分已经可用时，神经主干或共享偏差还能带来多少增益？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | F 主干预测、B 共享残差校正预测、M 排除查询单靶的条件均值、P 双靶减搭档的平均、T 三靶减互补双靶。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 每个查询从其他可见单靶、三个双靶和三靶等权计算 M。B 为 F 加上可见训练单靶的逐基因平均残差。同批构造 P 和 T，再按每折可见单靶确定组合。 |
| 计算式或目标 | ŷ = wF·F + wB·B + wM·M + wP·P + wT·T，全测另加 wS·S |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 加入共享残差候选的对照。 |

**相关配置**　[FMPT](FMPT.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [FMPT](FMPT.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.691748 | 0.208815 | 0.918607 | 0.730449 | +0.016792 | +0.014141 |
| GSE90063 · 全测 | 0.654305 | 0.409793 | 0.896464 | 0.663704 | +0.029109 | +0.014796 |
| GSE211862 · 零测 | 0.650574 | 0.366007 | 0.815614 | 0.401837 | +0.003526 | +0.000179 |
| GSE211862 · 全测 | 0.810531 | 0.682506 | 0.939227 | 0.725250 | +0.005250 | +0.000112 |
| **四项等权平均** | **0.701790** | **0.416780** | **0.892478** | **0.630310** | **+0.013669** | **+0.007307** |

与 [FMPT](FMPT.md) 逐方向比较，在 48 个方向中，35 个更高、11 个更低、2 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[no_backbone/freeze.py](../implementation/no_backbone-freeze.md) · [no_backbone/score.py](../implementation/no_backbone-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `FBMPT` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
