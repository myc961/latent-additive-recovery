# CHAT-GNN · 主干与校正

[配置索引](README.md) · [同类比较](group-core.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　只靠扰动标签编码，模型能否利用相差一个靶点的条件之间的关系？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 潜空间相加后解码 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 8 个条件各为一个节点。用三位标签和靶点占比生成节点特征。两层逐通道 tanh 消息传递后，将查询节点减对照节点的 32 维表示加入潜空间。 恰好相差一个靶点的条件之间连边，例如 AB 与 B。图边表示标签差异。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p) + H(p) − H(0)，ŷ = D(z,b) − x 再按训练对照取均值 |
| 训练、校准与选点 | 逐细胞表达重建平方误差，主干按验证重建 MSE 选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive、[CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1) 的通道注意力。 |
| 设计性质 | 图消息传递适配。八节点图及对照中心化由本项目定义。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.683263 | 0.239137 | 0.917699 | 0.726153 | +0.008307 |
| GSE90063 · 全测 | 0.625308 | 0.370292 | 0.894113 | 0.643014 | +0.000111 |
| GSE211862 · 零测 | 0.640196 | 0.240020 | 0.809070 | 0.337335 | −0.006852 |
| GSE211862 · 全测 | 0.804408 | 0.672610 | 0.934577 | 0.683630 | −0.000874 |
| **四项等权平均** | **0.688294** | **0.380515** | **0.888865** | **0.597533** | **+0.000173** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，25 个更高、23 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [more_seeds/model.py](../implementation/more_seeds-model.md) · [more_seeds/fit.py](../implementation/more_seeds-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `CHAT-GNN` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
