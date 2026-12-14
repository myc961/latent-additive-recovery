# CHAT-GNN_Ridge · 图分支消融

[配置索引](README.md) · [同类比较](group-graph-head.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**补充 · 3 个种子**　图主干的残差是否需要非线性网络来校正？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive + CHAT-GNN 主干。 |
| 模块与开关 | 八节点条件图逐通道注意力 → 十特征线性校正，无基因嵌入。 |
| 改动位置与计算 | 用标准化训练特征解释可见单靶实测效应与图主干预测 F 的差，预测时加回该差值。 |
| 计算式或目标 | ŷ = F + xᵀβ + b |
| 训练、校准与选点 | 对可见单靶训练残差做岭回归，惩罚系数 10，截距不惩罚。没有逐轮选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN<br>🟧 本轮新增 · 岭回归 |
| 灵感与出处 | [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)、[Ridge regression（1970）](https://doi.org/10.1080/00401706.1970.10488634) |
| 设计性质 | 线性对照 |

**相关配置**　[CHAT-GNN](CHAT-GNN.md) · [INR](INR.md) · [CHAT-GNN_INR](CHAT-GNN_INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

比较使用相同的图主干和三个共同种子。对照配置页面还包含另外三个种子，页面总体均分会不同。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.669830 | 0.129011 | 0.913216 | 0.692038 | −0.009923 | −0.024862 |
| GSE90063 · 全测 | 0.623141 | 0.368340 | 0.897054 | 0.660493 | −0.000932 | −0.024883 |
| GSE211862 · 零测 | 0.622068 | 0.185007 | 0.757453 | 0.273257 | −0.022586 | −0.021774 |
| GSE211862 · 全测 | 0.805052 | 0.669714 | 0.933887 | 0.655340 | −0.000296 | −0.001802 |
| **四项等权平均** | **0.680023** | **0.338018** | **0.875402** | **0.570282** | **−0.008434** | **−0.018330** |

与 [CHAT-GNN_INR](CHAT-GNN_INR.md) 逐方向比较，在 48 个方向中，5 个更高、43 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [followup/head_controls.py](../implementation/followup-head_controls.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/limited.csv)

原始分数表按 `CHAT-GNN_Ridge` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
