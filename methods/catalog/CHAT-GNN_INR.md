# CHAT-GNN_INR · 主干与校正

[配置索引](README.md) · [同类比较](group-core.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干冻结后，训练侧差分与基因身份是否还能解释单靶预测偏差？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive，训练表达编码器、扰动编码器与解码器。选好主干再冻结，单独训练校正头。 |
| 模块与开关 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 潜空间相加后解码 → INR 基因坐标残差头 |
| 改动位置与计算 | 对照表达与批次进入表达编码器，三位扰动标签进入扰动编码器。 8 个条件各为一个节点。用三位标签和靶点占比生成节点特征。两层逐通道 tanh 消息传递后，将查询节点减对照节点的 32 维表示加入潜空间。 恰好相差一个靶点的条件之间连边，例如 AB 与 B。图边表示标签差异。 用训练侧 10 个标准化特征和 6 维基因嵌入生成 32 维正弦隐层，输出每基因的残差。输入含双靶与三靶差分，不直接读取查询单靶答案。 |
| 计算式或目标 | z = Eₓ(x,b) + Eₚ(p) + H(p) − H(0)，ŷ = D(z,b) − x 再按训练对照取均值，再加 s × INR(特征, 基因编号)，s 为训练残差均方根，下限 0.0001 |
| 训练、校准与选点 | 逐细胞表达重建平方误差，主干按验证重建 MSE 选点。第二阶段用可见单靶拟合，最小化按 s² 缩放的效应 MSE，按验证均值 MSE 选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR、05 CHAT-GNN |
| 灵感与出处 | [PerturBench（2024，预印本）](https://arxiv.org/abs/2408.10609) 的 LatentAdditive、[CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1) 的通道注意力、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的坐标表示。 |
| 设计性质 | 两阶段适配。基因坐标校正同时增加了输入信息和模型容量。 |

**相关配置**　[LatentAdditive (Base)](Base.md) · [CHAT-GNN](CHAT-GNN.md) · [INR](INR.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [CHAT-GNN](CHAT-GNN.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.693132 | 0.273369 | 0.920032 | 0.730474 | +0.018177 | +0.009870 |
| GSE90063 · 全测 | 0.646978 | 0.400235 | 0.897856 | 0.655885 | +0.021781 | +0.021670 |
| GSE211862 · 零测 | 0.641135 | 0.260441 | 0.810093 | 0.350199 | −0.005913 | +0.000939 |
| GSE211862 · 全测 | 0.806621 | 0.675809 | 0.934935 | 0.681443 | +0.001340 | +0.002213 |
| **四项等权平均** | **0.696967** | **0.402463** | **0.890729** | **0.604500** | **+0.008846** | **+0.008673** |

与 [CHAT-GNN](CHAT-GNN.md) 逐方向比较，在 48 个方向中，38 个更高、10 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [more_seeds/model.py](../implementation/more_seeds-model.md) · [more_seeds/fit.py](../implementation/more_seeds-fit.md) · [calibrate.py](../implementation/calibrate.md) · [more_seeds/calibrate.py](../implementation/more_seeds-calibrate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `CHAT-GNN_INR` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
