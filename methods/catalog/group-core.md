# 主干与校正 · 8 项

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

图分支、群体损失、坐标残差头的三项开关。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [CHAT-GNN_INR](CHAT-GNN_INR.md) | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 潜空间相加后解码 → INR 基因坐标残差头 | [CHAT-GNN](CHAT-GNN.md) |
| [Effect_INR](Effect_INR.md) | 对照与三位扰动标签分别编码 → 群体均值辅助损失 → 潜空间相加后解码 → INR 基因坐标残差头 | [Effect](Effect.md) |
| [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 群体均值辅助损失 → 潜空间相加后解码 → INR 基因坐标残差头 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [INR](INR.md) | 对照与三位扰动标签分别编码 → 潜空间相加后解码 → INR 基因坐标残差头 | [LatentAdditive (Base)](Base.md) |
| [Effect](Effect.md) | 对照与三位扰动标签分别编码 → 群体均值辅助损失 → 潜空间相加后解码 | [LatentAdditive (Base)](Base.md) |
| [CHAT-GNN](CHAT-GNN.md) | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 潜空间相加后解码 | [LatentAdditive (Base)](Base.md) |
| [LatentAdditive (Base)](Base.md) | 对照与三位扰动标签分别编码 → 潜空间相加后解码 | 原版 |
| [CHAT-GNN_Effect](CHAT-GNN_Effect.md) | 对照与三位扰动标签分别编码 → 两层通道注意力条件图 → 群体均值辅助损失 → 潜空间相加后解码 | [CHAT-GNN](CHAT-GNN.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [CHAT-GNN_INR](CHAT-GNN_INR.md) | 0.693132 | 0.646978 | 0.641135 | 0.806621 | 0.696967 | +0.008846 |
| [Effect_INR](Effect_INR.md) | 0.681919 | 0.647098 | 0.650018 | 0.808372 | 0.696852 | +0.008731 |
| [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) | 0.687101 | 0.646315 | 0.645082 | 0.808459 | 0.696739 | +0.008619 |
| [INR](INR.md) | 0.684043 | 0.647200 | 0.648112 | 0.806719 | 0.696518 | +0.008398 |
| [Effect](Effect.md) | 0.672101 | 0.624220 | 0.650162 | 0.806920 | 0.688351 | +0.000230 |
| [CHAT-GNN](CHAT-GNN.md) | 0.683263 | 0.625308 | 0.640196 | 0.804408 | 0.688294 | +0.000173 |
| [LatentAdditive (Base)](Base.md) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | +0.000000 |
| [CHAT-GNN_Effect](CHAT-GNN_Effect.md) | 0.678004 | 0.622603 | 0.643195 | 0.807107 | 0.687727 | −0.000393 |
