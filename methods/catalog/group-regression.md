# 残差回归 · 6 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

在可见条件的预测残差上拟合截距与靶点项。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [WeightedIntercept](WeightedIntercept.md) 项目设计 | 按训练均值精度加权，方差向组内合并估计平滑，精度截到中位数的 10 倍。只估计共享截距。 | [Intercept](Intercept.md) |
| [PrecisionRidge](PrecisionRidge.md) 🟧 | 按训练均值精度加权，方差向组内合并估计平滑，精度截到中位数的 10 倍。保留共享截距，对三项靶点系数加岭惩罚。 | [Ridge](Ridge.md) |
| [PrecisionOLS](PrecisionOLS.md) 项目设计 | 按训练均值精度加权，方差向组内合并估计平滑，精度截到中位数的 10 倍。保留共享截距，对三项靶点系数不加惩罚。 | [PrecisionRidge](PrecisionRidge.md) |
| [Ridge](Ridge.md) 🟧 | 各支持条件等权。保留共享截距，对三项靶点系数加岭惩罚。 | [Intercept](Intercept.md) |
| [ZeroIntercept](ZeroIntercept.md) 🟧 | 按训练均值精度加权，方差向组内合并估计平滑，精度截到中位数的 10 倍。删除截距，对三项靶点系数加岭惩罚。 | [PrecisionRidge](PrecisionRidge.md) |
| [Intercept](Intercept.md) 项目设计 | 各支持条件等权。只估计共享截距。 | [LatentAdditive (Base)](Base.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [WeightedIntercept](WeightedIntercept.md) 项目设计 | 0.680598 | 0.646153 | 0.649706 | 0.808938 | 0.696349 | +0.008228 |
| [PrecisionRidge](PrecisionRidge.md) 🟧 | 0.679298 | 0.643849 | 0.649198 | 0.810493 | 0.695709 | +0.007589 |
| [PrecisionOLS](PrecisionOLS.md) 项目设计 | 0.675209 | 0.633717 | 0.647567 | 0.809905 | 0.691599 | +0.003479 |
| [Ridge](Ridge.md) 🟧 | 0.676036 | 0.632579 | 0.648320 | 0.809044 | 0.691495 | +0.003374 |
| [ZeroIntercept](ZeroIntercept.md) 🟧 | 0.675202 | 0.634116 | 0.648543 | 0.807333 | 0.691298 | +0.003178 |
| [Intercept](Intercept.md) 项目设计 | 0.676014 | 0.631239 | 0.647984 | 0.807509 | 0.690686 | +0.002566 |
