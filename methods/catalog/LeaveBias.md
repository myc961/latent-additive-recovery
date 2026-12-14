# LeaveBias · 内层校准

[配置索引](README.md) · [同类比较](group-inner.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　零测验证代理的训练单靶已经可见，可能高估主干和校正候选的可靠性。

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 零测组合 F 主干、B 校正预测、P 双靶差分、T 三靶差分。B 排除当前代理单靶。主干仍见过代理训练单靶。 |
| 改动位置与计算 | 只改变代理验证 B 的残差来源。外层预测仍用原主干。全测直接复用 Mix。 |
| 计算式或目标 | 零测 ŷ = 凸组合(F, B, P, T)，全测 ŷ = Mix |
| 训练、校准与选点 | 可见单靶验证 MSE 最小，权重非负且和为 1，跨批次、查询和基因共享。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · 非负堆叠回归 |
| 灵感与出处 | 本项目对验证集组合增加模拟缺测对照。借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 负对照，分离减少残差样本的影响。 |

**相关配置**　[Mix](Mix.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Mix](Mix.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.679795 | 0.178646 | 0.917118 | 0.724735 | +0.004839 | −0.009240 |
| GSE90063 · 全测 | 0.652109 | 0.409838 | 0.896559 | 0.652446 | +0.026912 | +0.000000 |
| GSE211862 · 零测 | 0.652382 | 0.369395 | 0.813760 | 0.400576 | +0.005334 | +0.000834 |
| GSE211862 · 全测 | 0.812019 | 0.683843 | 0.938509 | 0.714628 | +0.006738 | +0.000000 |
| **四项等权平均** | **0.699076** | **0.410430** | **0.891486** | **0.623096** | **+0.010956** | **−0.002102** |

与 [Mix](Mix.md) 逐方向比较，在 48 个方向中，7 个更高、17 个更低、24 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[inner_calibration/freeze.py](../implementation/inner_calibration-freeze.md) · [inner_calibration/score.py](../implementation/inner_calibration-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `LeaveBias` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
