# CHAT-GNN_Effect_SiLU_NoContrast · 图分支消融

[配置索引](README.md) · [同类比较](group-graph-head.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**补充 · 3 个种子**　在 SiLU 校正中，显式组合特征有多少作用？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive + CHAT-GNN + Effect 主干。 |
| 模块与开关 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 屏蔽六个输入 → 拼接基因嵌入 → SiLU 残差。 |
| 改动位置与计算 | 对标准化后的六列直接组合特征置零，只保留主干单靶预测、对照均值与标准差、主干对照预测。主干仍见组合。 |
| 计算式或目标 | ŷ = F + s·SiLU校正(x屏蔽, 基因编号) |
| 训练、校准与选点 | 按训练残差均方根归一化平方误差，按可见单靶验证 MSE 最低选点，最多 160 轮，耐心 20 轮。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR、05 CHAT-GNN<br>🟧 本轮新增 · OCCAM |
| 灵感与出处 | [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)、[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1) 的组均值监督适配、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的项目消融 |
| 设计性质 | 特征消融 |

**相关配置**　[CHAT-GNN_Effect](CHAT-GNN_Effect.md) · [INR](INR.md) · [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

比较使用相同的图主干和三个共同种子。对照配置页面还包含另外三个种子，页面总体均分会不同。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.688702 | 0.220448 | 0.916390 | 0.706210 | +0.008950 | +0.000489 |
| GSE90063 · 全测 | 0.647722 | 0.400810 | 0.898242 | 0.653485 | +0.023649 | +0.001100 |
| GSE211862 · 零测 | 0.643214 | 0.267126 | 0.807994 | 0.352057 | −0.001440 | −0.001337 |
| GSE211862 · 全测 | 0.808122 | 0.676807 | 0.937038 | 0.692911 | +0.002773 | −0.000019 |
| **四项等权平均** | **0.696940** | **0.391298** | **0.889916** | **0.601166** | **+0.008483** | **+0.000058** |

与 [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) 逐方向比较，在 48 个方向中，27 个更高、21 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [followup/head_controls.py](../implementation/followup-head_controls.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/limited.csv)

原始分数表按 `CHAT-GNN_Effect_SiLU_NoContrast` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
