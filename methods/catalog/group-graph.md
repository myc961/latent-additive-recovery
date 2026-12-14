# 图机制对照 · 6 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

比较真实邻接、固定重连、自消息与损失聚合方式。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [CHAT-GNN_Weighted_INR](CHAT-GNN_Weighted_INR.md) 🟦 03、05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 按组平均逐细胞误差 → 潜空间相加后解码 → INR 基因坐标残差头 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Rewired_INR](CHAT-GNN_Rewired_INR.md) 🟦 03、05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图（固定重连） → 潜空间相加后解码 → INR 基因坐标残差头 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Self_INR](CHAT-GNN_Self_INR.md) 🟦 03、05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图（仅自身） → 潜空间相加后解码 → INR 基因坐标残差头 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Weighted](CHAT-GNN_Weighted.md) 🟦 05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 按组平均逐细胞误差 → 潜空间相加后解码 | [CHAT-GNN_Effect](CHAT-GNN_Effect.md) |
| [CHAT-GNN_Rewired](CHAT-GNN_Rewired.md) 🟦 05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图（固定重连） → 潜空间相加后解码 | [CHAT-GNN](CHAT-GNN.md) |
| [CHAT-GNN_Self](CHAT-GNN_Self.md) 🟦 05 | 对照与三位扰动标签分别编码 → 两层通道注意力条件图（仅自身） → 潜空间相加后解码 | [CHAT-GNN](CHAT-GNN.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [CHAT-GNN_Weighted_INR](CHAT-GNN_Weighted_INR.md) 🟦 03、05 | 0.689489 | 0.647607 | 0.643991 | 0.807961 | 0.697262 | +0.009141 |
| [CHAT-GNN_Rewired_INR](CHAT-GNN_Rewired_INR.md) 🟦 03、05 | 0.688363 | 0.647100 | 0.645460 | 0.806118 | 0.696760 | +0.008640 |
| [CHAT-GNN_Self_INR](CHAT-GNN_Self_INR.md) 🟦 03、05 | 0.686012 | 0.647445 | 0.639087 | 0.806883 | 0.694857 | +0.006736 |
| [CHAT-GNN_Weighted](CHAT-GNN_Weighted.md) 🟦 05 | 0.679840 | 0.625410 | 0.644520 | 0.806240 | 0.689003 | +0.000882 |
| [CHAT-GNN_Rewired](CHAT-GNN_Rewired.md) 🟦 05 | 0.677148 | 0.625684 | 0.645486 | 0.804798 | 0.688279 | +0.000158 |
| [CHAT-GNN_Self](CHAT-GNN_Self.md) 🟦 05 | 0.676502 | 0.625627 | 0.639654 | 0.804877 | 0.686665 | −0.001455 |
