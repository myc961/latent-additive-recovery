# Tune001 · 微调后单主干校准

[配置索引](README.md) · [同类比较](group-tune.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md) · [完整原理与消融](../Tune001.md)

**主表 · 6 个种子**　群体微调之后，能否利用训练差分和验证校准进一步纠正预测偏差？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 复用已微调并选点的 Mean00，校准时冻结该主干。 |
| 模块与开关 | 三位依次为按组内训练细胞数加权、在线参数、共享偏差候选开。F 主干预测、B 共享残差校正预测、M 排除查询单靶的条件均值、P 双靶减搭档的平均、T 三靶减互补双靶。全测另加查询单靶的训练效应 S。 |
| 改动位置与计算 | 用微调选点相对初始权重的预测增量修正 F。B 为 F 加上可见训练单靶的逐基因平均残差。在可见单靶验证集重新拟合每折的组合权重。 |
| 计算式或目标 | ŷ = wF·F + wB·B + wM·M + wP·P + wT·T，全测另加 wS·S |
| 训练、校准与选点 | 按细胞数加权训练条件均值 MSE。直接用在线权重。在 0 至 40 步中按等权验证 MSE 最低选点。随后按可见单靶验证 MSE 求凸组合。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · OCCAM、非负堆叠回归 |
| 灵感与出处 | 群体监督借鉴 [OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1) 的思路，均方误差由本项目设定。借鉴 [Breiman 的非负组合回归（1996）](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)。固定验证集与权重和为 1 是本项目的约束。 |
| 设计性质 | 微调与校准组合，对照使用相同候选的未微调主干。 |

**相关配置**　[Mean00](Mean00.md) · [FBMPT](FBMPT.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

完整改动相对原版的收益包含校准。比较 FBMPT 可以观察在同样的候选校准策略下，增加微调的边际变化。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [FBMPT](FBMPT.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.691130 | 0.197355 | 0.918944 | 0.728409 | +0.016174 | −0.000618 |
| GSE90063 · 全测 | 0.654577 | 0.411072 | 0.897403 | 0.665671 | +0.029380 | +0.000272 |
| GSE211862 · 零测 | 0.652615 | 0.370999 | 0.816852 | 0.408956 | +0.005567 | +0.002041 |
| GSE211862 · 全测 | 0.810762 | 0.682810 | 0.938962 | 0.725583 | +0.005480 | +0.000230 |
| **四项等权平均** | **0.702271** | **0.415559** | **0.893040** | **0.632155** | **+0.014151** | **+0.000481** |

与 [FBMPT](FBMPT.md) 逐方向比较，在 48 个方向中，35 个更高、11 个更低、2 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[mean_ema/train.py](../implementation/mean_ema-train.md) · [mean_calibration/calibrate.py](../implementation/mean_calibration-calibrate.md) · [mean_calibration/evaluate.py](../implementation/mean_calibration-evaluate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Tune001` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
