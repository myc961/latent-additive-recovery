# LatentAdditive (Base) · 主干与校正

[配置索引](README.md) · [同类比较](group-core.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md) · [完整原理与消融](../Base.md)

**主表 · 6 个种子**　同一靶点出现在不同组合里，如何从可见条件估计它单独作用的平均效应？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 潜空间相加后解码 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p)，ŷ = D(z,b) − x 再按训练对照取均值 |
| 训练、校准与选点 | 逐细胞表达重建平方误差，主干按验证重建 MSE 选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 11 PerturBench LatentAdditive |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive。 |
| 设计性质 | 已发表模型的三靶任务适配。 |

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.674956 | 0.158023 | 0.915879 | 0.720587 |
| GSE90063 · 全测 | 0.625197 | 0.368748 | 0.897696 | 0.644114 |
| GSE211862 · 零测 | 0.647048 | 0.350221 | 0.810525 | 0.395983 |
| GSE211862 · 全测 | 0.805282 | 0.674481 | 0.933607 | 0.697420 |
| **四项等权平均** | **0.688120** | **0.387868** | **0.889427** | **0.614526** |

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [more_seeds/model.py](../implementation/more_seeds-model.md) · [more_seeds/fit.py](../implementation/more_seeds-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Base` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
