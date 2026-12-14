# CHAT-GNN_Weighted · 图机制对照

[配置索引](README.md) · [同类比较](group-graph.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　比较相同组间权重下，先逐细胞平方与先求群体均值两种损失。

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 按组平均逐细胞误差 → 潜空间相加后解码 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 8 个条件各为一个节点。用三位标签和靶点占比生成节点特征。两层逐通道 tanh 消息传递后，将查询节点减对照节点的 32 维表示加入潜空间。 恰好相差一个靶点的条件之间连边，例如 AB 与 B。图边表示标签差异。 小批内按批次和非对照条件分组，各非空组等权。每个组先算各细胞残差的平方范数，再取平均。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p) + H(p) − H(0)，ŷ = D(z,b) − x 再按训练对照取均值 |
| 训练、校准与选点 | 逐细胞表达重建平方误差 + 0.2 × 组均逐细胞平方误差，主干按验证重建 MSE 选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive、[CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1) 的通道注意力。具体对照由本项目构造。 |
| 设计性质 | 图机制对照。控制辅助损失的聚合顺序，系数保持为 0.2。 |

**相关配置**　[LatentAdditive (Base)](Base.md) · [CHAT-GNN](CHAT-GNN.md) · [CHAT-GNN_Effect](CHAT-GNN_Effect.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN_Effect](CHAT-GNN_Effect.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.679840 | 0.235028 | 0.918174 | 0.734602 | +0.004885 | +0.001837 |
| GSE90063 · 全测 | 0.625410 | 0.368128 | 0.894462 | 0.645104 | +0.000213 | +0.002806 |
| GSE211862 · 零测 | 0.644520 | 0.221798 | 0.813791 | 0.355689 | −0.002528 | +0.001326 |
| GSE211862 · 全测 | 0.806240 | 0.674952 | 0.935714 | 0.699894 | +0.000959 | −0.000867 |
| **四项等权平均** | **0.689003** | **0.374977** | **0.890535** | **0.608822** | **+0.000882** | **+0.001275** |

与 [CHAT-GNN_Effect](CHAT-GNN_Effect.md) 逐方向比较，在 48 个方向中，33 个更高、15 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[followup/model.py](../implementation/followup-model.md) · [followup/fit.py](../implementation/followup-fit.md) · [graph_repeat/model.py](../implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../implementation/graph_repeat-fit.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `CHAT-GNN_Weighted` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
