# 从 LatentAdditive 到各个组合

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](origins.md) · [强化学习与预训练](origins.md#training)

类别行汇总该类成员涉及的来源。具体配置的标记见各行链接。

[CellFMPT、Tune001、S 的论文依据与设计沿革](cts/README.md) · [四种组合消融](cts/results.md) · [训练曲线](cts/curves.md)

[P、R、S 七项消融](prs/README.md) · [29 类改动的出处与创新点](provenance.md)

新增消融的 P、R、S 分别指配对保留、可靠性学习和共享与特异效应。下文 Pool、FMPT 的同名字母沿用各自定义。

[首页](../README.md) · [全部 29 类配置](catalog/README.md) · [主表](../results/exploration/README.md) · [训练曲线](../learning-curves/README.md)

一项改动可以发生在主干内部、训练目标、冻结后的预测校正，或最终的预测融合。位置不同，验证其贡献的对照也不同。

## 先看四个实例

| 配置 | 从左到右的计算过程 | 应重点比较的对象 |
| --- | --- | --- |
| [Tune001](catalog/Tune001.md) 🟧 | [原版](catalog/Base.md) → [Mean00](catalog/Mean00.md) 微调 → 加入共享残差候选 → 学习验证权重 | [FBMPT](catalog/FBMPT.md) 保留校准，省略微调。另用 [Tune000](catalog/Tune000.md) 去掉偏差候选 |
| [SumABC](catalog/SumABC.md) 🟧 | 同一份原版预测分别经过 [PairGlobal](catalog/PairGlobal.md)、[Sub11](catalog/Sub11.md)、[Dual111](catalog/Dual111.md)，各自减去原版，再把三份修正量加回一次原版 | [MeanABC](catalog/MeanABC.md) 将同样的修正量取平均。[SumAC](catalog/SumAC.md) 去掉子空间分支 |
| [CellFMPT](catalog/CellFMPT.md) 🟧 | 冻结原版 → 用训练细胞组内变异取前 8 个主方向 → 在该空间和正交补中分别给 F、M、P、T 赋权 → 两部分相加 | [FMPT](catalog/FMPT.md) 使用同一组候选，只拟合一套权重 |
| [Pool11100](catalog/Pool11100.md) 🟦 03、05 🟧 | 各自产生 [CHAT-GNN_INR](catalog/CHAT-GNN_INR.md)、[Effect_INR](catalog/Effect_INR.md) 和 [PrecisionShrink](catalog/PrecisionShrink.md) 的预测 → 对齐 2,000 个基因 → 等权平均 | [Pool11000](catalog/Pool11000.md) 去掉第三项。还需比较相同主干份数的原版集成 |

## 主干、训练目标和校正头

| 组件 | 加在什么位置 | 依据和本项目的处理 |
| --- | --- | --- |
| [LatentAdditive](Base.md) 🟦 11 | 输入到解码器 | [PerturBench](https://arxiv.org/abs/2408.10609) 分开编码起始状态和干预。这里用三位标签表示多靶条件 |
| [CHAT-GNN](catalog/CHAT-GNN.md) 🟦 05 | 扰动的潜表示 | 借鉴[逐通道邻居加权](https://arxiv.org/html/2503.00578v1)。这里构成 8 节点条件图，差一个靶点才连边，例如 AB 与 B |
| [Effect](catalog/Effect.md) 🟧 | 训练损失 | 借鉴 [OCCAM](https://arxiv.org/abs/2611.21959) 的效应监督思路。这里在重建目标上加 0.2 倍小批条件均值误差 |
| [INR](catalog/INR.md) 🟦 03 | 主干训练结束后 | 借鉴 [TabINR](https://arxiv.org/abs/2510.01136) 的坐标表示。本项目用 10 个训练特征与 6 维基因嵌入预测残差 |
| [Gate](catalog/group-gate.md) 🟧 | 候选融合 | 用 softmax 分配各候选的权重。开关决定候选来源、逐基因门控和相关损失 |
| [Set](catalog/group-set.md) 🟦 🟧 | 组级预测 | 用可见条件组成集合。比较均值聚合与单头交叉注意力，不直接将单细胞当作靶点序列 |

## 编号按所在系列解读

| 系列 | 从左到右的含义 | 示例 |
| --- | --- | --- |
| [Tune](catalog/group-tune.md) 🟧 | 训练组按样本量或等权、当前或指数平均的参数、是否加入共享偏差候选 | 001 选择样本量权重、当前参数、加入偏差候选 |
| [Gate](catalog/group-gate.md) 🟧 | 差分及其残差校正、背景均值、逐基因门控、相关损失 | 1111 打开四项 |
| [Cross](catalog/group-cross.md) 🟦 🟧 | 条件图、均值损失、逐基因门控、相关损失 | 0111 无图，开启另三项 |
| [Sum 和 Mean](catalog/group-correction.md) 🟧 | A 为零剂量偏差校正，B 为条件子空间，C 为双分支残差 | SumAB 相加两份修正量。字母在这里表示分支 |
| [Pool](catalog/group-pool.md) 🟦 🟧 | G、E、P、R、N 分别为下表的五个候选 | 11100 取前三项，00011 取最后两项 |

### Pool 的五个候选

| 位 | 直接成员 | 上游与额外处理 |
| --- | --- | --- |
| G | [CHAT-GNN_INR](catalog/CHAT-GNN_INR.md) | 条件图主干 → 冻结 → 坐标残差校正 |
| E | [Effect_INR](catalog/Effect_INR.md) | 群体监督主干 → 冻结 → 坐标残差校正 |
| P | [PrecisionShrink](catalog/PrecisionShrink.md) | 原版 → 方差加权差分及收缩 → 验证校准 |
| R | [PrecisionRidge](catalog/PrecisionRidge.md) | 原版 → 条件残差精度加权岭回归 |
| N | [Gate1111](catalog/Gate1111.md) | 原版 → 差分与背景候选 → 神经门控及相关损失 |

P、R、N 复用原版主干。Pool11111 虽合并五份输出，只涉及三份主干。Pool11100 是查看排名后选出的示例。多个方案共用相同测试数据，组合增益仍需在独立数据上确认。

## 单靶预测候选

以恢复 A 为例，Y 表示同批训练条件相对对照的效应。下列字母用于 Tune、FMPT 等校准系列，独立于上面的 Pool 编号。

| 候选 | F、M、P、T 等怎样得到 |
| --- | --- |
| F | 当前主干对单靶 A 的预测 |
| B | 在 F 上加可见单靶共享的逐基因残差，具体估计范围按配置规定 |
| M | 排除当前查询单靶后，对其余可见非对照条件的效应等权平均 |
| P | 双靶减搭档的均值，即 [(Y_AB − Y_B) + (Y_AC − Y_C)] / 2，代理查询只取可见搭档 |
| T | 三靶减互补双靶，即 Y_ABC − Y_BC |
| S | A 单靶训练效应，只可能在全测中使用 |

[Mix](catalog/Mix.md) 全测包含 S，[Mix_FBPT](catalog/Mix_FBPT.md) 全测仍排除 S。各配置是否采用某项由该页明确说明。分数反映与实测平均效应的一致程度，单凭分数无法判断具体的生物相互作用。
