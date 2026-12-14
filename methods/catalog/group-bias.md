# 偏差校正 · 8 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

共享偏差是否需要缩放？在不同主干上重复检查。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [ScaledBias:Effect](ScaledBias-Effect.md) 🟧 | 主干已加入 0.2 倍小批条件均值损失。共享训练残差。验证集确定统一缩放比例。 | [Bias:Effect](Bias-Effect.md) |
| [ScaledBias:CHAT-GNN](ScaledBias-CHAT-GNN.md) 🟦 05 | 图分支在仅差一个靶点的条件间传播信息。共享训练残差。验证集确定统一缩放比例。 | [Bias:CHAT-GNN](Bias-CHAT-GNN.md) |
| [ScaledBias:CHAT-GNN_Effect](ScaledBias-CHAT-GNN_Effect.md) 🟦 05 🟧 | 图分支在仅差一个靶点的条件间传播信息。主干已加入 0.2 倍小批条件均值损失。共享训练残差。验证集确定统一缩放比例。 | [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) |
| [ScaledBias:Base](ScaledBias-Base.md) 项目设计 | 共享训练残差。验证集确定统一缩放比例。 | [Bias:Base](Bias-Base.md) |
| [Bias:Base](Bias-Base.md) 项目设计 | 共享训练残差。固定全量加回。 | [LatentAdditive (Base)](Base.md) |
| [Bias:CHAT-GNN](Bias-CHAT-GNN.md) 🟦 05 | 图分支在仅差一个靶点的条件间传播信息。共享训练残差。固定全量加回。 | [CHAT-GNN](CHAT-GNN.md) |
| [Bias:Effect](Bias-Effect.md) 🟧 | 主干已加入 0.2 倍小批条件均值损失。共享训练残差。固定全量加回。 | [Effect](Effect.md) |
| [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) 🟦 05 🟧 | 图分支在仅差一个靶点的条件间传播信息。主干已加入 0.2 倍小批条件均值损失。共享训练残差。固定全量加回。 | [CHAT-GNN_Effect](CHAT-GNN_Effect.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [ScaledBias:Effect](ScaledBias-Effect.md) 🟧 | 0.687323 | 0.650614 | 0.648909 | 0.808369 | 0.698804 | +0.010683 |
| [ScaledBias:CHAT-GNN](ScaledBias-CHAT-GNN.md) 🟦 05 | 0.697925 | 0.650037 | 0.639998 | 0.806986 | 0.698736 | +0.010616 |
| [ScaledBias:CHAT-GNN_Effect](ScaledBias-CHAT-GNN_Effect.md) 🟦 05 🟧 | 0.693158 | 0.649600 | 0.643177 | 0.808767 | 0.698675 | +0.010555 |
| [ScaledBias:Base](ScaledBias-Base.md) 项目设计 | 0.689514 | 0.650606 | 0.646860 | 0.807227 | 0.698552 | +0.010431 |
| [Bias:Base](Bias-Base.md) 项目设计 | 0.692551 | 0.650820 | 0.644442 | 0.804408 | 0.698055 | +0.009935 |
| [Bias:CHAT-GNN](Bias-CHAT-GNN.md) 🟦 05 | 0.699583 | 0.650287 | 0.635992 | 0.804787 | 0.697662 | +0.009542 |
| [Bias:Effect](Bias-Effect.md) 🟧 | 0.690294 | 0.650619 | 0.644071 | 0.805542 | 0.697632 | +0.009511 |
| [Bias:CHAT-GNN_Effect](Bias-CHAT-GNN_Effect.md) 🟦 05 🟧 | 0.694263 | 0.649850 | 0.639395 | 0.805998 | 0.697377 | +0.009256 |
