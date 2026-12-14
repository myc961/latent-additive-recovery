# Intercept · 残差回归

[配置索引](README.md) · [同类比较](group-regression.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干在可见扰动上的残差，能否用于修正目标单靶的预测？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 各支持条件等权。只估计共享截距。 |
| 改动位置与计算 | 每批每基因用可见单、双、三靶的训练效应减预测，取残差均值。零测校准时剔除代理单靶的训练统计。 |
| 计算式或目标 | ŷA = FA + α·β₀，α ∈ [0,1] |
| 训练、校准与选点 | 按训练残差平方误差拟合，不加正则。每折按可见单靶验证 MSE 求共享缩放 α。 |
| [文献来源](../origins.md) | 项目设计 · 该项未单列新的外部依据 |
| 灵感与出处 | 项目设计。用条件标签回归已有主干的训练残差，精度、缩放和正则规则均在本项目设定。 |
| 设计性质 | 截距对照，去掉所有靶点斜率。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.676014 | 0.157164 | 0.916072 | 0.720650 | +0.001058 |
| GSE90063 · 全测 | 0.631239 | 0.377535 | 0.897768 | 0.647352 | +0.006042 |
| GSE211862 · 零测 | 0.647984 | 0.357858 | 0.810296 | 0.400688 | +0.000936 |
| GSE211862 · 全测 | 0.807509 | 0.678580 | 0.934895 | 0.705835 | +0.002227 |
| **四项等权平均** | **0.690686** | **0.392784** | **0.889758** | **0.618631** | **+0.002566** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，40 个更高、8 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[residual_ridge/freeze.py](../implementation/residual_ridge-freeze.md) · [residual_ridge/score.py](../implementation/residual_ridge-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Intercept` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
