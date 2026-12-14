# 234 项实验配置索引

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

类别行汇总该类成员涉及的来源。具体配置的标记见各行链接。

[**查看 234 项逐条标记与原论文编号**](origins.csv) · [表格模型、图网络与其他改进的来源](../origins.md)

[P、R、S 七项消融](../prs/README.md) · [29 类改动的出处与创新点](../provenance.md)

本目录保留历史 234 项。新七项使用相同的原版参照，另列在新增消融页。

[首页](../../README.md) · [模块与组合关系](../modules.md) · [192 项主表](../../results/exploration/README.md) · [42 项补充](../../results/exploration/supplement.md) · [全部说明 CSV](configurations.csv) · [四指标与对照 CSV](scores.csv) · [代码目录](../implementation/README.md)

**从一个名字查到整套实现。** 例如 [Pool11100](Pool11100.md) 由三份预测等权组合。打开成员 [CHAT-GNN_INR](CHAT-GNN_INR.md)，可以继续查看条件图如何连接、残差头如何训练，以及去掉残差头的结果。

| 阅读目标 | 入口 |
| --- | --- |
| 原版与三种重点改动 | [Base](Base.md) · [Tune001](Tune001.md) · [SumABC](SumABC.md) · [CellFMPT](CellFMPT.md) |
| 判断改动来自哪一步 | [开关含义](../modules.md) · [消融表](../../results/ablations.md) |
| 先看结果再看原理 | [按分数排序](../../results/exploration/README.md) · [早期和不完整设置](../../results/exploration/supplement.md) |
| 核对每个数字 | [核验范围](../../VERIFICATION.md) · [配置核验程序](check.py) |

## 按改动类型查找

234 是配置数。同一模型可以有多个开关组合，固定预测的重新加权也占一行。有些统计对照完全不训练神经网络。每项都写明主干、改动位置、组合方式、计算式、损失或拟合方式、灵感来源、对应实现和同条件比较。项目自行设置的变体按实际依据说明，尚未做独立新颖性判定。

### 六种子主表

| 类别 | 配置数 | 检验的问题 | 示例 |
| --- | ---: | --- | --- |
| [主干与校正](group-core.md) 🟦 🟧 | 8 | 图分支、群体损失、坐标残差头的三项开关。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [图机制对照](group-graph.md) 🟦 | 6 | 比较真实邻接、固定重连、自消息与损失聚合方式。 | [CHAT-GNN_Rewired](CHAT-GNN_Rewired.md) |
| [偏差校正](group-bias.md) 🟦 🟧 | 8 | 共享偏差是否需要缩放？在不同主干上重复检查。 | [ScaledBias:Base](ScaledBias-Base.md) |
| [零剂量校正](group-anchor.md) 项目设计 | 3 | 对照输入仍有预测偏移时，应该扣除多少？ | [PairGlobal](PairGlobal.md) |
| [差分校正](group-precision.md) 🟧 | 5 | 利用训练方差和样本量决定差分的可信程度。 | [PrecisionShrink](PrecisionShrink.md) |
| [残差回归](group-regression.md) 🟧 | 6 | 在可见条件的预测残差上拟合截距与靶点项。 | [PrecisionRidge](PrecisionRidge.md) |
| [跨批次残差](group-batch.md) 🟧 | 8 | 比较共享和分批回归、交互特征与批次偏移。 | [Batch101](Batch101.md) |
| [潜空间相减](group-latent.md) 项目设计 | 4 | 检验相减的位置以及校正系数是否应随输入变化。 | [Diff11](Diff11.md) |
| [解码器低秩适配](group-adapter.md) 🟧 | 8 | 比较更新的秩、偏置与监督信号。 | [Adapter111](Adapter111.md) |
| [双分支网络](group-dual.md) 🟧 | 8 | 分开拟合同批共享偏移与扰动特异残差。 | [Dual111](Dual111.md) |
| [群体微调](group-mean.md) 🟧 | 4 | 按条件均值继续训练，比较加权方式和参数平均。 | [Mean00](Mean00.md) |
| [条件集合](group-set.md) 🟦 🟧 | 8 | 把可见条件视作集合，用均值或注意力读出。 | [Set111](Set111.md) |
| [门控消融](group-gate.md) 🟧 | 16 | 比较差分、背景均值、神经门控及相关性损失。 | [Gate1111](Gate1111.md) |
| [跨主干门控](group-cross.md) 🟦 🟧 | 12 | 在不同图分支和群体损失主干上使用同类门控。 | [Cross1111](Cross1111.md) |
| [提升树](group-boost.md) 🟧 | 8 | 比较树模型直接预测效应和学习残差。 | [Boost111](Boost111.md) |
| [验证选型](group-select.md) 🟧 | 1 | 逐折用验证结果在门控配置中选择。 | [ValChoice](ValChoice.md) |
| [验证集组合](group-mix.md) 🟧 | 4 | 将模型、共享偏差和组合差分按验证误差加权。 | [Mix](Mix.md) |
| [内层校准](group-inner.md) 🟧 | 2 | 检验模拟隐藏可见单靶时校准会如何变化。 | [InnerMix](InnerMix.md) |
| [主干对照](group-control.md) 🟧 | 3 | 比较是否使用主干预测、共享偏差。 | [FBMPT](FBMPT.md) |
| [单主干校准](group-cal.md) 🟦 🟧 | 6 | 对不同主干和候选集合分别估计融合权重。 | [Cal111](Cal111.md) |
| [校准目标](group-obj.md) 🟧 | 6 | 比较中心化、逆方差加权和共享偏差开关。 | [Obj111](Obj111.md) |
| [微调后单主干校准](group-tune.md) 🟧 | 8 | 先微调条件均值，再校准多种候选。 | [Tune001](Tune001.md) |
| [条件间变异](group-subspace.md) 🟧 | 6 | 用条件均值划分子空间，再收缩预测。 | [Sub11](Sub11.md) |
| [条件内变异](group-cell.md) 🟧 | 10 | 用同条件细胞的波动划分子空间，再分别赋权。 | [CellFMPT](CellFMPT.md) |
| [预测组合](group-correction.md) 🟧 | 8 | 同一份原版预测，加上不同校正量的和或均值。 | [SumABC](SumABC.md) |
| [预测等权集成](group-pool.md) 🟦 🟧 | 26 | 先平均多个分支的预测向量，再计算指标。 | [Pool11100](Pool11100.md) |

### 补充实验

| 类别 | 配置数 | 检验的问题 | 示例 |
| --- | ---: | --- | --- |
| [早期试验](group-early.md) 🟦 🟧 | 26 | 结构、预训练、传统回归、路由与单步策略梯度。 | [All](early-All.md) |
| [图分支消融](group-graph-head.md) 🟦 🟧 | 14 | 改变校正头的激活、差分特征或基因标识。 | [CHAT-GNN_INR_NoGene](CHAT-GNN_INR_NoGene.md) |
| [仅全测](group-full.md) 🟧 | 2 | 检查组合差分对可见目标单靶的额外贡献。 | [Mix_FBSPT](Mix_FBSPT.md) |

## 评分范围

- 主表 192 项各有 6 个种子和 48 个方向。另有 26 项只用 1905，14 项只用 1905、1906、1907，两项只在全测下用 6 个种子。补充配置与主表配置对照时，在主表中只取对应的种子和方向。
- 所有比较都用同一方向内的未取整分数计算。每页的额外对照用于解释构成，属于事后整理的相近配置。存在多项差异时，分差无法单独归因于某一个模块。
- 早期 [Ridge](early-Ridge.md) 使用十维特征，六种子 [Ridge](Ridge.md) 使用条件残差回归。两个编号在数据表中分别记作 s/Ridge 和 Ridge。其余单种子配置也统一使用 s/ 前缀。
- [跨种子推理成本对照](../../results/exploration/supplement.md)另外列出。先平均预测再评分，与逐个评分后取平均可能得到不同结果。这里仅统计原 234 项。
