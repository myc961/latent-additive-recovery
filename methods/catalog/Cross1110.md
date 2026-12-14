# Cross1110 · 跨主干门控

[配置索引](README.md) · [同类比较](group-cross.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　图分支和群体损失是否改变同一校正层的效果？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 的 CHAT-GNN_Effect 变体，主干选点后冻结，只训练门控。 |
| 模块与开关 | G=1 八条件图两层传播，E=1 增加条件均值监督，N=1 逐基因 SiLU 门控，C=0 仅用均方损失。 |
| 改动位置与计算 | 图中相差一靶的条件连边。按当前主干 F 重建候选，含 F、单靶残差校正、全测单靶均值、双靶和三靶差分及其残差校正、两种背景均值。零测以其余单靶作代理。全测按批次将单靶训练细胞分半，互换输入和监督。门控读取候选跨批均值及其相对 F 的绝对偏差，隐藏层宽 12。 |
| 计算式或目标 | 预测 = Σ 候选值 × softmax(逐基因门控分数)，初始 F 权重为 0.5 |
| 训练、校准与选点 | 主干用细胞重建加 0.2 倍小批组均值误差。门控用混合后预测的标准化 MSE。Adam 最多 100 步，耐心 15 步，按跨批平均的可见单靶验证 MSE 选最低点，含第 0 步。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 05 CHAT-GNN<br>🟧 本轮新增 · Noise2Noise、OCCAM、局部专家混合 |
| 灵感与出处 | [局部专家混合（1991）](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf) 启发候选加权，[Noise2Noise（2018）](https://proceedings.mlr.press/v80/lehtinen18a.html) 启发分半监督。[CHAT-GNN（ICDM 2024）](https://ieeexplore.ieee.org/document/10884168) [公式 6（2025 年预印本）](https://arxiv.org/html/2503.00578v1) 启发逐通道图传播。[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1) 启发效应监督，本项目另定损失。 |
| 设计性质 | 跨主干组合，固定门控和候选种类，比较替换主干的影响。 |

**相关配置**　[CHAT-GNN_Effect](CHAT-GNN_Effect.md) · [Gate1110](Gate1110.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Gate1110](Gate1110.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.683916 | 0.261439 | 0.916329 | 0.727149 | +0.008961 | +0.002795 |
| GSE90063 · 全测 | 0.640011 | 0.390829 | 0.896337 | 0.649968 | +0.014815 | −0.000887 |
| GSE211862 · 零测 | 0.645536 | 0.240820 | 0.810643 | 0.348850 | −0.001512 | −0.003572 |
| GSE211862 · 全测 | 0.804500 | 0.674277 | 0.936256 | 0.680310 | −0.000781 | +0.002013 |
| **四项等权平均** | **0.693491** | **0.391841** | **0.889891** | **0.601569** | **+0.005370** | **+0.000087** |

与 [Gate1110](Gate1110.md) 逐方向比较，在 48 个方向中，23 个更高、25 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[model.py](../implementation/model.md) · [fit.py](../implementation/fit.md) · [cross_gate/inputs.py](../implementation/cross_gate-inputs.md) · [cross_gate/train.py](../implementation/cross_gate-train.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Cross1110` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
