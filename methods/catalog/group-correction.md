# 预测组合 · 8 项

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

同一份原版预测，加上不同校正量的和或均值。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

A 是 [零剂量校正](PairGlobal.md)，B 是 [条件子空间收缩](Sub11.md)，C 是 [双分支残差](Dual111.md)。Sum 将修正量求和，Mean 取修正量均值。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [SumABC](SumABC.md) | PairGlobal（零剂量偏移） ＋ Sub11（条件子空间收缩） ＋ Dual111（共享和特异残差） → 修正量相加 | [MeanABC](MeanABC.md) |
| [SumBC](SumBC.md) | Sub11（条件子空间收缩） ＋ Dual111（共享和特异残差） → 修正量相加 | [MeanBC](MeanBC.md) |
| [SumAB](SumAB.md) | PairGlobal（零剂量偏移） ＋ Sub11（条件子空间收缩） → 修正量相加 | [MeanAB](MeanAB.md) |
| [MeanBC](MeanBC.md) | Sub11（条件子空间收缩） ＋ Dual111（共享和特异残差） → 修正量取平均 | [SumBC](SumBC.md) |
| [MeanAB](MeanAB.md) | PairGlobal（零剂量偏移） ＋ Sub11（条件子空间收缩） → 修正量取平均 | [SumAB](SumAB.md) |
| [MeanABC](MeanABC.md) | PairGlobal（零剂量偏移） ＋ Sub11（条件子空间收缩） ＋ Dual111（共享和特异残差） → 修正量取平均 | [SumABC](SumABC.md) |
| [SumAC](SumAC.md) | PairGlobal（零剂量偏移） ＋ Dual111（共享和特异残差） → 修正量相加 | [MeanAC](MeanAC.md) |
| [MeanAC](MeanAC.md) | PairGlobal（零剂量偏移） ＋ Dual111（共享和特异残差） → 修正量取平均 | [SumAC](SumAC.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [SumABC](SumABC.md) | 0.686366 | 0.653615 | 0.652990 | 0.808072 | 0.700261 | +0.012140 |
| [SumBC](SumBC.md) | 0.687843 | 0.653514 | 0.649591 | 0.808101 | 0.699762 | +0.011642 |
| [SumAB](SumAB.md) | 0.685853 | 0.651922 | 0.651318 | 0.807831 | 0.699231 | +0.011111 |
| [MeanBC](MeanBC.md) | 0.682557 | 0.645055 | 0.648672 | 0.808646 | 0.696233 | +0.008112 |
| [MeanAB](MeanAB.md) | 0.680604 | 0.640837 | 0.649416 | 0.807618 | 0.694619 | +0.006498 |
| [MeanABC](MeanABC.md) | 0.679785 | 0.639772 | 0.649763 | 0.808152 | 0.694368 | +0.006248 |
| [SumAC](SumAC.md) | 0.675260 | 0.635199 | 0.653004 | 0.808334 | 0.692949 | +0.004829 |
| [MeanAC](MeanAC.md) | 0.675728 | 0.631566 | 0.650876 | 0.807422 | 0.691398 | +0.003277 |
