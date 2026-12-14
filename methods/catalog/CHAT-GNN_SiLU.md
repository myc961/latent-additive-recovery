# CHAT-GNN_SiLU · 图分支消融

[配置索引](README.md) · [同类比较](group-graph-head.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**补充 · 3 个种子**　正弦激活对误差校正是否必要？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive + CHAT-GNN 主干。 |
| 模块与开关 | 八节点条件图逐通道注意力 → 十特征投影 + 6 维基因嵌入 → SiLU 校正头。 |
| 改动位置与计算 | 保留输入、隐层宽度与线性输出，只将正弦激活改为 SiLU，逐基因加回尺度化残差。 |
| 计算式或目标 | ŷ = F + s·线性层(SiLU(h)) |
| 训练、校准与选点 | 按训练残差均方根归一化平方误差，按可见单靶验证 MSE 最低选点，最多 160 轮，耐心 20 轮。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR、05 CHAT-GNN |
| 灵感与出处 | [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的项目消融 |
| 设计性质 | 激活函数替换 |

**相关配置**　[CHAT-GNN](CHAT-GNN.md) · [INR](INR.md) · [CHAT-GNN_INR](CHAT-GNN_INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

比较使用相同的图主干和三个共同种子。对照配置页面还包含另外三个种子，页面总体均分会不同。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.695431 | 0.271837 | 0.918455 | 0.727532 | +0.015679 | +0.000739 |
| GSE90063 · 全测 | 0.648721 | 0.402245 | 0.898045 | 0.660519 | +0.024648 | +0.000698 |
| GSE211862 · 零测 | 0.644442 | 0.180100 | 0.811395 | 0.304569 | −0.000212 | +0.000600 |
| GSE211862 · 全测 | 0.806727 | 0.674658 | 0.935032 | 0.669899 | +0.001379 | −0.000127 |
| **四项等权平均** | **0.698830** | **0.382210** | **0.890732** | **0.590630** | **+0.010374** | **+0.000478** |

与 [CHAT-GNN_INR](CHAT-GNN_INR.md) 逐方向比较，在 48 个方向中，32 个更高、16 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [followup/head_controls.py](../implementation/followup-head_controls.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/limited.csv)

原始分数表按 `CHAT-GNN_SiLU` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
