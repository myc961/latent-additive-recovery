# Adapter011 · 解码器低秩适配

[配置索引](README.md) · [同类比较](group-adapter.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干按细胞重建，条件均值仍可能有系统偏移。能否用少量参数修正？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 原主干冻结，只训练解码器末层的增量。 |
| 模块与开关 | R=0 秩 2，B=1 学习逐基因偏置，C=1 加配对差分损失。 |
| 改动位置与计算 | 用末层输入的同批均值 H，经 128→2→2,000 的线性映射修正预测 F。新增 6,256 个参数，初始修正为零。差分只比较相差一靶的可见非对照条件。 |
| 计算式或目标 | 预测 = F + HUV/2 + 逐基因偏置 |
| 训练、校准与选点 | 训练用条件均值 MSE 加 0.25 倍差分 MSE，整体除以训练效应均方。Adam 最多 150 步，耐心 20 步，按含第 0 步的验证组均值 MSE 最低点选取。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · LoRA |
| 灵感与出处 | [LoRA（2021，预印本）](https://arxiv.org/abs/2106.09685) 启发冻结主干与低秩更新。末层均值计算、秩和损失组合由本项目设定。 |
| 设计性质 | 组件消融，固定其余开关，检查额外差分监督的作用。 |

**相关配置**　[Adapter010](Adapter010.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Adapter010](Adapter010.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.676785 | 0.152763 | 0.916123 | 0.720906 | +0.001830 | +0.000033 |
| GSE90063 · 全测 | 0.634335 | 0.381572 | 0.896233 | 0.648902 | +0.009139 | −0.000061 |
| GSE211862 · 零测 | 0.648871 | 0.361083 | 0.811721 | 0.405924 | +0.001823 | +0.000227 |
| GSE211862 · 全测 | 0.807262 | 0.677699 | 0.934887 | 0.703116 | +0.001980 | −0.000171 |
| **四项等权平均** | **0.691813** | **0.393279** | **0.889741** | **0.619712** | **+0.003693** | **+0.000007** |

与 [Adapter010](Adapter010.md) 逐方向比较，在 48 个方向中，26 个更高、22 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[decoder_adapter/source.py](../implementation/decoder_adapter-source.md) · [decoder_adapter/inputs.py](../implementation/decoder_adapter-inputs.md) · [decoder_adapter/train.py](../implementation/decoder_adapter-train.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Adapter011` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
