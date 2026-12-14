# CHAT-GNN_Effect_Perm2 · 图分支消融

[配置索引](README.md) · [同类比较](group-graph-head.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**补充 · 3 个种子**　跨靶点正确共享同一基因编号是否重要？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive + CHAT-GNN + Effect 主干。 |
| 模块与开关 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 保留正弦校正和嵌入容量，按靶点重映射基因索引。 |
| 改动位置与计算 | 用固定置换种子 20261213 打乱索引序列。对三种靶点位置循环移位 0、667、1,334 位。只换嵌入索引，实测值与特征顺序保持原样。 |
| 计算式或目标 | ŷ = F + s·INR(x, π靶点(基因编号)) |
| 训练、校准与选点 | 按训练残差均方根归一化平方误差，按可见单靶验证 MSE 最低选点，最多 160 轮，耐心 20 轮。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR、05 CHAT-GNN<br>🟧 本轮新增 · OCCAM |
| 灵感与出处 | [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)、[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1) 的组均值监督适配、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的项目消融 |
| 设计性质 | 基因身份置换对照 2 |

**相关配置**　[CHAT-GNN_Effect](CHAT-GNN_Effect.md) · [INR](INR.md) · [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

比较使用相同的图主干和三个共同种子。对照配置页面还包含另外三个种子，页面总体均分会不同。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.678310 | 0.252111 | 0.915855 | 0.721032 | −0.001442 | −0.009903 |
| GSE90063 · 全测 | 0.627130 | 0.371136 | 0.898546 | 0.642408 | +0.003057 | −0.019491 |
| GSE211862 · 零测 | 0.642728 | 0.273309 | 0.809216 | 0.351940 | −0.001926 | −0.001823 |
| GSE211862 · 全测 | 0.807671 | 0.676506 | 0.936032 | 0.683640 | +0.002322 | −0.000470 |
| **四项等权平均** | **0.688960** | **0.393265** | **0.889912** | **0.599755** | **+0.000503** | **−0.007922** |

与 [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) 逐方向比较，在 48 个方向中，4 个更高、44 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [gene_id/id_control.py](../implementation/gene_id-id_control.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/limited.csv)

原始分数表按 `CHAT-GNN_Effect_Perm2` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
