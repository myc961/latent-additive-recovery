# Boost001 · 提升树

[配置索引](README.md) · [同类比较](group-boost.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　候选之间的非线性关系，能否由树模型学出？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 原主干冻结，追加直方图梯度提升树。 |
| 模块与开关 | D=0 不加组合差分，M=0 不加背景均值，R=1 回归主干残差。 |
| 改动位置与计算 | 基于同折原主干预测 F 和 F 加搭档单靶平均残差，全测另含目标单靶均值。零测以其余单靶作代理。全测按批次将单靶训练细胞分半，互换输入和监督。先跨批等权训练，推断时分批预测。 |
| 计算式或目标 | 预测 = F + GBDT(候选值)，训练标签 = 实测效应 − F |
| 训练、校准与选点 | 平方损失，学习率 0.1，最多 12 叶，固定 48 轮，按单靶效应尺度的验证 MSE 取最早最低轮。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · HistGradientBoosting 实现文档、梯度提升 |
| 灵感与出处 | [Friedman 的梯度提升（2001）](https://doi.org/10.1214/aos/1013203451) 与 [HistGradientBoostingRegressor](https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.HistGradientBoostingRegressor.html)。特征来自项目门控实验。 |
| 设计性质 | 组件消融，固定其余开关，检查残差回归的作用。 |

**相关配置**　[Boost000](Boost000.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Boost000](Boost000.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.674772 | 0.173316 | 0.916550 | 0.724417 | −0.000184 | +0.026437 |
| GSE90063 · 全测 | 0.631284 | 0.380799 | 0.899349 | 0.657909 | +0.006087 | +0.013044 |
| GSE211862 · 零测 | 0.647165 | 0.356976 | 0.810571 | 0.404800 | +0.000117 | +0.022118 |
| GSE211862 · 全测 | 0.804580 | 0.675452 | 0.933813 | 0.696216 | −0.000702 | +0.011348 |
| **四项等权平均** | **0.689450** | **0.396636** | **0.890071** | **0.620836** | **+0.001330** | **+0.018237** |

与 [Boost000](Boost000.md) 逐方向比较，在 48 个方向中，44 个更高、4 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[factor_gate/inputs.py](../implementation/factor_gate-inputs.md) · [boost/core.py](../implementation/boost-core.md) · [boost/train.py](../implementation/boost-train.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Boost001` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
