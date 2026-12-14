# All · 早期试验

[配置索引](README.md) · [同类比较](group-early.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**早期初筛 · 1 个种子**　加入组合交互后，是否还需要调制细胞状态？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 主干与新增模块联合更新。 |
| 模块与开关 | 交互投影 R + 门控集合注意力 G + FiLM 缩放和平移。 |
| 改动位置与计算 | 在细胞支路增加标签调制，再与两条组合支路的修正相加。All 只指本轮三个开关。 |
| 计算式或目标 | h = z ⊙ (1 + tanh γ) + β + u + R + G |
| 训练、校准与选点 | 按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 18 Set Transformer<br>🟧 本轮新增 · AttentionPert、FiLM |
| 灵感与出处 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[Set Transformer（2019）](https://proceedings.mlr.press/v97/lee19d.html)、[FiLM（2017，预印本）](https://arxiv.org/abs/1709.07871) |
| 设计性质 | 三模块组合 |

**相关配置**　[Residual](early-Residual.md) · [GateSet](early-GateSet.md) · [FiLM](early-FiLM.md) · [Residual_GateSet](early-Residual_GateSet.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Residual_GateSet](early-Residual_GateSet.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.683552 | 0.181478 | 0.919328 | 0.729889 | +0.003863 | +0.004054 |
| GSE90063 · 全测 | 0.629072 | 0.371147 | 0.902088 | 0.637281 | +0.002089 | +0.001006 |
| GSE211862 · 零测 | 0.651896 | 0.330561 | 0.815258 | 0.399060 | +0.013789 | +0.018862 |
| GSE211862 · 全测 | 0.808551 | 0.677215 | 0.937186 | 0.694431 | +0.002167 | +0.001109 |
| **四项等权平均** | **0.693268** | **0.390100** | **0.893465** | **0.615165** | **+0.005477** | **+0.006258** |

与 [Residual_GateSet](early-Residual_GateSet.md) 逐方向比较，在 48 个方向中，27 个更高、21 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[六组消融/model.py](../implementation/early-six-model.md) · [六组消融/fit.py](../implementation/early-six-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `All` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
