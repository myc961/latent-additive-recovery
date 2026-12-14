# CellFMPT · 条件内变异

[配置索引](README.md) · [同类比较](group-cell.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md) · [完整原理与消融](../CellFMPT.md)

**主表 · 6 个种子**　同一扰动条件内细胞间的表达波动，能否帮助判定不同预测来源的可信度？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 按条件内变异主轴分空间拟合。F 主干预测、M 排除查询单靶的条件均值、P 双靶减搭档的平均、T 三靶减互补双靶。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 仅用对照、三种双靶和三靶的训练细胞，各减去同批同组均值。取前 8 个主成分，分别校准投影 Π 及其正交补。 |
| 计算式或目标 | ŷ = ΠDw₁ + (I−Π)Dw₂，D 为逐批候选矩阵 |
| 训练、校准与选点 | 两个空间分别最小化可见单靶验证 MSE，每套权重非负、和为 1，跨批次与代理共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · PCA 综述、非负堆叠回归 |
| 灵感与出处 | 投影思路见 [Jolliffe 与 Cadima 的 PCA 综述（2016）](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/)。借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 条件内投影校准，保留两个互补分量。 |

**相关配置**　[FMPT](FMPT.md) · [MPT](MPT.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

FMPT 使用同一组候选和单套权重。另可与 [SwapFMPT](SwapFMPT.md) 比较，观察打乱基因与投影方向的对应关系后发生的变化。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [FMPT](FMPT.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.678271 | 0.192724 | 0.918498 | 0.737738 | +0.003315 | +0.000664 |
| GSE90063 · 全测 | 0.638109 | 0.383710 | 0.898360 | 0.652671 | +0.012912 | −0.001400 |
| GSE211862 · 零测 | 0.654915 | 0.362593 | 0.826134 | 0.401213 | +0.007867 | +0.004520 |
| GSE211862 · 全测 | 0.812737 | 0.685730 | 0.933785 | 0.709143 | +0.007456 | +0.002318 |
| **四项等权平均** | **0.696008** | **0.406189** | **0.894194** | **0.625191** | **+0.007887** | **+0.001525** |

与 [FMPT](FMPT.md) 逐方向比较，在 48 个方向中，26 个更高、22 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[cell_modes/calibrate.py](../implementation/cell_modes-calibrate.md) · [cell_modes/evaluate.py](../implementation/cell_modes-evaluate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `CellFMPT` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
