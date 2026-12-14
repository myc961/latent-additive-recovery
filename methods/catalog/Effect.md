# Effect · 主干与校正

[配置索引](README.md) · [同类比较](group-core.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　逐细胞重建可能更关注细胞数多的条件。加入组均值监督能否改善条件效应？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 群体均值辅助损失 → 潜空间相加后解码 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 小批内按批次和非对照条件分组，各非空组等权。每个组先平均细胞残差，再求均值向量的平方范数。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p)，ŷ = D(z,b) − x 再按训练对照取均值 |
| 训练、校准与选点 | 逐细胞表达重建平方误差 + 0.2 × 组均残差向量的平方范数均值，主干按验证重建 MSE 选点。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · OCCAM |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive、[OCCAM（2026，预印本）](https://arxiv.org/abs/2611.21959) 的效应监督思路。 |
| 设计性质 | 本项目的损失适配。辅助项采用组均值误差，未照搬原文损失。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.672101 | 0.149254 | 0.913117 | 0.723533 | −0.002855 |
| GSE90063 · 全测 | 0.624220 | 0.367374 | 0.898361 | 0.647730 | −0.000977 |
| GSE211862 · 零测 | 0.650162 | 0.293169 | 0.811707 | 0.371131 | +0.003114 |
| GSE211862 · 全测 | 0.806920 | 0.674660 | 0.935004 | 0.681326 | +0.001639 |
| **四项等权平均** | **0.688351** | **0.371114** | **0.889547** | **0.605930** | **+0.000230** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，20 个更高、28 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [more_seeds/model.py](../implementation/more_seeds-model.md) · [more_seeds/fit.py](../implementation/more_seeds-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Effect` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
