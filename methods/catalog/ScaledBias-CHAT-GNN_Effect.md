# ScaledBias:CHAT-GNN_Effect · 偏差校正

[配置索引](README.md) · [同类比较](group-bias.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干是否在不同单靶上重复出现相似的逐基因偏差？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 的 CHAT-GNN_Effect 版本。 |
| 模块与开关 | 图分支在仅差一个靶点的条件间传播信息。主干已加入 0.2 倍小批条件均值损失。共享训练残差。验证集确定统一缩放比例。 |
| 改动位置与计算 | F 表示该主干预测。以同批训练对照为参照，逐基因计算可见单靶训练效应减预测，再对单靶与批次等权平均为 d。所有批次使用同一个 d。 |
| 计算式或目标 | ŷ = F + αd，0 ≤ α ≤ 1 |
| 训练、校准与选点 | 用可见单靶验证 MSE 的一维最小二乘解求 α，截断到 [0,1]，零分母取 0。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN<br>🟧 本轮新增 · OCCAM |
| 灵感与出处 | 逐通道邻居加权借鉴 [CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1)。群体监督借鉴 [OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1) 的思路，均方误差由本项目设定。共享偏差为本项目的简化对照，动机来自去掉基因标识后的消融。 |
| 设计性质 | 缩放对照，检验是否需要部分校正。 |

**相关配置**　[CHAT-GNN_Effect](CHAT-GNN_Effect.md) · [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.693158 | 0.258101 | 0.916941 | 0.726191 | +0.018202 | −0.001105 |
| GSE90063 · 全测 | 0.649600 | 0.403829 | 0.896534 | 0.647324 | +0.024403 | −0.000249 |
| GSE211862 · 零测 | 0.643177 | 0.245252 | 0.812438 | 0.361525 | −0.003871 | +0.003782 |
| GSE211862 · 全测 | 0.808767 | 0.678474 | 0.938092 | 0.701251 | +0.003486 | +0.002769 |
| **四项等权平均** | **0.698675** | **0.396414** | **0.891001** | **0.609073** | **+0.010555** | **+0.001299** |

与 [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) 逐方向比较，在 48 个方向中，32 个更高、16 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[bias_six/controls.py](../implementation/bias_six-controls.md) · [gene_bias/freeze.py](../implementation/gene_bias-freeze.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `ScaledBias:CHAT-GNN_Effect` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
