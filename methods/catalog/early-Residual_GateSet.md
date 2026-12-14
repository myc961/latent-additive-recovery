# Residual_GateSet · 早期试验

[配置索引](README.md) · [同类比较](group-early.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**早期初筛 · 1 个种子**　显式交互和可变搭档权重能否互补？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 主干与新增模块联合更新。 |
| 模块与开关 | 两两及三元交互投影 R + 活跃靶点门控注意力 G。 |
| 改动位置与计算 | 两个分支并行修正扰动表示。单靶查询时 R 为零，G 仍可贡献。 |
| 计算式或目标 | h = z + u + R + G |
| 训练、校准与选点 | 按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 18 Set Transformer<br>🟧 本轮新增 · AttentionPert |
| 灵感与出处 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[Set Transformer（2019）](https://proceedings.mlr.press/v97/lee19d.html) |
| 设计性质 | 双模块组合 |

**相关配置**　[Residual](early-Residual.md) · [GateSet](early-GateSet.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Residual](early-Residual.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.679498 | 0.168653 | 0.920585 | 0.733585 | −0.000191 | −0.000839 |
| GSE90063 · 全测 | 0.628066 | 0.371271 | 0.890345 | 0.630655 | +0.001083 | −0.000051 |
| GSE211862 · 零测 | 0.633035 | 0.322729 | 0.796273 | 0.364744 | −0.005072 | −0.014891 |
| GSE211862 · 全测 | 0.807442 | 0.675488 | 0.938306 | 0.695591 | +0.001058 | −0.000041 |
| **四项等权平均** | **0.687010** | **0.384535** | **0.886377** | **0.606144** | **−0.000781** | **−0.003956** |

与 [Residual](early-Residual.md) 逐方向比较，在 48 个方向中，22 个更高、26 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[六组消融/model.py](../implementation/early-six-model.md) · [六组消融/fit.py](../implementation/early-six-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `Residual_GateSet` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
