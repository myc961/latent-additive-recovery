# Mix_FBSPT · 仅全测

[配置索引](README.md) · [同类比较](group-full.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**补充 · 6 个种子，仅全测**　可见目标单靶之外，组合差分还能否提供信息？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive，仅全测，六种子分别求权重。 |
| 模块与开关 | F 主干预测、B 主干加共享偏差、S 单靶训练均值效应、P 双靶减搭档均值、T 三靶减双靶。 |
| 改动位置与计算 | B 的逐基因偏差取各批次和可见单靶训练残差均值。每折每种子拟合一组跨基因、批次和单靶共享的非负权重。 |
| 计算式或目标 | ŷ = wF·F + wB·B + wS·S + wP·P + wT·T，Σw = 1 |
| 训练、校准与选点 | 最小化单靶验证效应 MSE，枚举活跃权重集合求解。选主干和拟合权重共用验证集，没有新增训练轮次。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | [Breiman · Stacked regressions（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) 的非负组合思路，权重和约束为项目设计。 |
| 设计性质 | 全测五路组合 |

**相关配置**　[Mix_FBS](Mix_FBS.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

该项只有全测数据。零测没有可见目标单靶训练均值 S，不填零测，也不计算四设置平均。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Mix_FBS](Mix_FBS.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 全测 | 0.652109 | 0.409838 | 0.896559 | 0.652446 | +0.026912 | +0.000660 |
| GSE211862 · 全测 | 0.812019 | 0.683843 | 0.938509 | 0.714628 | +0.006738 | +0.000987 |

与 [Mix_FBS](Mix_FBS.md) 逐方向比较，在 24 个方向中，17 个更高、7 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[blend/freeze_mix.py](../implementation/blend-freeze_mix.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/limited.csv)

原始分数表按 `Mix_FBSPT` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
