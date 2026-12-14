# Mix · 验证集组合

[配置索引](README.md) · [同类比较](group-mix.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　共享偏差之外，显式相减得到的候选是否还有额外信息？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | F 主干预测、B 共享残差校正预测、P 双靶减搭档的平均、T 三靶减互补双靶。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | B 为 F 加上可见训练单靶的逐基因平均残差。P、T 若启用则由同批训练条件均值相减得到。零测沿用 FBPT，全测沿用 FBSPT。 |
| 计算式或目标 | ŷ = wF·F + wB·B + wP·P + wT·T，全测另加 wS·S |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 按测量设置复用预先确定的候选组合。 |

**相关配置**　[Mix_FBPT](Mix_FBPT.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Mix_FBPT](Mix_FBPT.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.689035 | 0.197113 | 0.918124 | 0.725362 | +0.014079 | +0.000000 |
| GSE90063 · 全测 | 0.652109 | 0.409838 | 0.896559 | 0.652446 | +0.026912 | +0.000790 |
| GSE211862 · 零测 | 0.651549 | 0.370620 | 0.816467 | 0.408556 | +0.004501 | +0.000000 |
| GSE211862 · 全测 | 0.812019 | 0.683843 | 0.938509 | 0.714628 | +0.006738 | +0.003834 |
| **四项等权平均** | **0.701178** | **0.415354** | **0.892415** | **0.625248** | **+0.013057** | **+0.001156** |

与 [Mix_FBPT](Mix_FBPT.md) 逐方向比较，在 48 个方向中，15 个更高、9 个更低、24 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[blend/freeze_mix.py](../implementation/blend-freeze_mix.md) · [blend/score_mix.py](../implementation/blend-score_mix.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Mix` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
