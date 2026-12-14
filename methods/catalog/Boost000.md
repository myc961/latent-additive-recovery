# Boost000 · 提升树

[配置索引](README.md) · [同类比较](group-boost.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　候选之间的非线性关系，能否由树模型学出？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 原主干冻结，追加直方图梯度提升树。 |
| 模块与开关 | D=0 不加组合差分，M=0 不加背景均值，R=0 直接回归单靶效应。 |
| 改动位置与计算 | 基于同折原主干预测 F 和 F 加搭档单靶平均残差，全测另含目标单靶均值。零测以其余单靶作代理。全测按批次将单靶训练细胞分半，互换输入和监督。先跨批等权训练，推断时分批预测。 GSE211862 全测 Myod1 第 1、3、4 组的 Top20 预测为常数，Pearson 无定义。 |
| 计算式或目标 | 预测 = GBDT(候选值)，训练标签 = 实测效应 |
| 训练、校准与选点 | 平方损失，学习率 0.1，最多 12 叶，固定 48 轮，按单靶效应尺度的验证 MSE 取最早最低轮。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · HistGradientBoosting 实现文档、梯度提升 |
| 灵感与出处 | [Friedman 的梯度提升（2001）](https://doi.org/10.1214/aos/1013203451) 与 [HistGradientBoostingRegressor](https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.HistGradientBoostingRegressor.html)。特征来自项目门控实验。 |
| 设计性质 | 最简对照，检查基础校正相对原主干的变化。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.648334 | 0.275028 | 0.915534 | 0.551196 | −0.026621 |
| GSE90063 · 全测 | 0.618239 | 0.364994 | 0.903213 | 0.417141 | −0.006957 |
| GSE211862 · 零测 | 0.625047 | 0.313747 | 0.809555 | 0.099744 | −0.022001 |
| GSE211862 · 全测 | 0.793231 | 0.658164 | — | 0.307113 | −0.012050 |
| **四项等权平均** | **0.671213** | **0.402983** | **—** | **0.343799** | **−0.016908** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，6 个更高、42 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

「—」表示组成分数中有无定义值，未把它替换为 0。

## 实现与数据

[factor_gate/inputs.py](../implementation/factor_gate-inputs.md) · [boost/core.py](../implementation/boost-core.md) · [boost/train.py](../implementation/boost-train.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Boost000` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
