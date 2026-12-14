# PairOne · 零剂量校正

[配置索引](README.md) · [同类比较](group-anchor.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　单靶预测是否带有与零剂量重建相同的系统偏移？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 同批训练对照输入单靶和零剂量两次。全部扣除零剂量偏移。 |
| 改动位置与计算 | F₀ 为零剂量解码均值减实测训练对照均值。在同批单靶预测效应中扣去其相应份额。 |
| 计算式或目标 | ŷ = FA − F₀ |
| 训练、校准与选点 | 比例固定为 1，不用验证集选比例。 |
| [文献来源](../origins.md) | 项目设计 · 该项未单列新的外部依据 |
| 灵感与出处 | 项目设计，参考配对相减的方差恒等式。零剂量偏移可能有偏，不能假设校正必然降低误差。 |
| 设计性质 | 固定扣除对照。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.309002 | −0.104088 | 0.763117 | 0.295061 | −0.365954 |
| GSE90063 · 全测 | 0.263490 | 0.055234 | 0.606684 | −0.115744 | −0.361707 |
| GSE211862 · 零测 | 0.651741 | 0.393079 | 0.800838 | 0.399375 | +0.004693 |
| GSE211862 · 全测 | 0.778482 | 0.650372 | 0.885776 | 0.643350 | −0.026799 |
| **四项等权平均** | **0.500679** | **0.248649** | **0.764104** | **0.305511** | **−0.187442** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，6 个更高、42 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[paired_anchor/freeze.py](../implementation/paired_anchor-freeze.md) · [paired_anchor/score.py](../implementation/paired_anchor-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `PairOne` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
