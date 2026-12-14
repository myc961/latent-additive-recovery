# Adapter000 · 解码器低秩适配

[配置索引](README.md) · [同类比较](group-adapter.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　主干按细胞重建，条件均值仍可能有系统偏移。能否用少量参数修正？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | LatentAdditive 原主干冻结，只训练解码器末层的增量。 |
| 模块与开关 | R=0 秩 2，B=0 无额外偏置，C=0 只监督组均值。 |
| 改动位置与计算 | 用末层输入的同批均值 H，经 128→2→2,000 的线性映射修正预测 F。新增 4,256 个参数，初始修正为零。 |
| 计算式或目标 | 预测 = F + HUV/2 |
| 训练、校准与选点 | 训练用条件均值 MSE，整体除以训练效应均方。Adam 最多 150 步，耐心 20 步，按含第 0 步的验证组均值 MSE 最低点选取。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · LoRA |
| 灵感与出处 | [LoRA（2021，预印本）](https://arxiv.org/abs/2106.09685) 启发冻结主干与低秩更新。末层均值计算、秩和损失组合由本项目设定。 |
| 设计性质 | 最简对照，检查基础校正相对原主干的变化。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.676744 | 0.153201 | 0.916272 | 0.720884 | +0.001788 |
| GSE90063 · 全测 | 0.633998 | 0.381266 | 0.896756 | 0.649207 | +0.008801 |
| GSE211862 · 零测 | 0.648861 | 0.360416 | 0.812020 | 0.405540 | +0.001813 |
| GSE211862 · 全测 | 0.807235 | 0.677527 | 0.934921 | 0.702476 | +0.001953 |
| **四项等权平均** | **0.691709** | **0.393103** | **0.889992** | **0.619527** | **+0.003589** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，42 个更高、6 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[decoder_adapter/source.py](../implementation/decoder_adapter-source.md) · [decoder_adapter/inputs.py](../implementation/decoder_adapter-inputs.md) · [decoder_adapter/train.py](../implementation/decoder_adapter-train.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Adapter000` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
