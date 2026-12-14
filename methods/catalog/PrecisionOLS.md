# PrecisionOLS · 残差回归

[配置索引](README.md) · [同类比较](group-regression.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干在可见扰动上的残差，能否用于修正目标单靶的预测？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 按训练均值精度加权，方差向组内合并估计平滑，精度截到中位数的 10 倍。保留共享截距，对三项靶点系数不加惩罚。 |
| 改动位置与计算 | 每批每基因用可见单、双、三靶的训练效应减预测，按靶点是否出现回归残差。零测校准时剔除代理单靶的训练统计。 |
| 计算式或目标 | ŷA = FA + α·(β₀ + βA)，α ∈ [0,1] |
| 训练、校准与选点 | 按训练残差平方误差拟合，不加正则。每折按可见单靶验证 MSE 求共享缩放 α。 |
| [文献来源](../origins.md) | 项目设计 · 该项未单列新的外部依据 |
| 灵感与出处 | 项目设计。用条件标签回归已有主干的训练残差，精度、缩放和正则规则均在本项目设定。 |
| 设计性质 | 正则消融，去掉岭惩罚。 |

**相关配置**　[PrecisionRidge](PrecisionRidge.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [PrecisionRidge](PrecisionRidge.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.675209 | 0.158383 | 0.916282 | 0.721458 | +0.000253 | −0.004089 |
| GSE90063 · 全测 | 0.633717 | 0.381967 | 0.897311 | 0.652450 | +0.008520 | −0.010132 |
| GSE211862 · 零测 | 0.647567 | 0.350774 | 0.810371 | 0.396180 | +0.000519 | −0.001632 |
| GSE211862 · 全测 | 0.809905 | 0.679877 | 0.935801 | 0.704679 | +0.004623 | −0.000588 |
| **四项等权平均** | **0.691599** | **0.392750** | **0.889941** | **0.618692** | **+0.003479** | **−0.004110** |

与 [PrecisionRidge](PrecisionRidge.md) 逐方向比较，在 48 个方向中，3 个更高、45 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[residual_ridge/freeze.py](../implementation/residual_ridge-freeze.md) · [residual_ridge/score.py](../implementation/residual_ridge-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `PrecisionOLS` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
