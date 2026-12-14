# Effect_INR · 主干与校正

[配置索引](README.md) · [同类比较](group-core.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　逐细胞重建可能更关注细胞数多的条件。加入组均值监督能否改善条件效应？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。选好主干再冻结，单独训练校正头。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 群体均值辅助损失 → 潜空间相加后解码 → INR 基因坐标残差头 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 小批内按批次和非对照条件分组，各非空组等权。每个组先平均细胞残差，再求均值向量的平方范数。 用训练侧 10 个标准化特征和 6 维基因嵌入生成 32 维正弦隐层，输出每基因的残差。输入含双靶与三靶差分，不直接读取查询单靶答案。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p)，ŷ = D(z,b) − x 再按训练对照取均值，再加 s × INR(特征, 基因编号)，s 为训练残差均方根，下限 0.0001 |
| 训练、校准与选点 | 逐细胞表达重建平方误差 + 0.2 × 组均残差向量的平方范数均值，主干按验证重建 MSE 选点。第二阶段用可见单靶拟合，最小化按 s² 缩放的效应 MSE，按验证均值 MSE 选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR<br>🟧 本轮新增 · OCCAM |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive、[OCCAM（2026，预印本）](https://arxiv.org/abs/2611.21959) 的效应监督思路、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的坐标表示。 |
| 设计性质 | 两阶段适配。基因坐标校正同时增加了输入信息和模型容量。 |

**相关配置**　[LatentAdditive (Base)](Base.md) · [Effect](Effect.md) · [INR](INR.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Effect](Effect.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.681919 | 0.186534 | 0.916361 | 0.727458 | +0.006963 | +0.009818 |
| GSE90063 · 全测 | 0.647098 | 0.399115 | 0.898249 | 0.652465 | +0.021902 | +0.022878 |
| GSE211862 · 零测 | 0.650018 | 0.308852 | 0.812349 | 0.380941 | +0.002970 | −0.000144 |
| GSE211862 · 全测 | 0.808372 | 0.677601 | 0.935617 | 0.677398 | +0.003090 | +0.001452 |
| **四项等权平均** | **0.696852** | **0.393025** | **0.890644** | **0.609565** | **+0.008731** | **+0.008501** |

与 [Effect](Effect.md) 逐方向比较，在 48 个方向中，38 个更高、10 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [more_seeds/model.py](../implementation/more_seeds-model.md) · [more_seeds/fit.py](../implementation/more_seeds-fit.md) · [calibrate.py](../implementation/calibrate.md) · [more_seeds/calibrate.py](../implementation/more_seeds-calibrate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Effect_INR` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
