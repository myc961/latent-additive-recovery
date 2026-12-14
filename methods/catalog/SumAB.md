# SumAB · 预测组合

[配置索引](README.md) · [同类比较](group-correction.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　不同校正是否互补？在已有输出上检验校正方向与总幅度。

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 同一冻结的 LatentAdditive，记其预测为 F。 |
| 模块与开关 | PairGlobal（零剂量偏移） ＋ Sub11（条件子空间收缩） → 修正量相加 |
| 改动位置与计算 | 按验证系数扣减模型给对照预测的非零效应。按可见条件均值生成投影，对空间内外分别收缩。每项修正量 δ 都等于该分支预测减 F。字母表示校正分支，与三靶标签无关。 |
| 计算式或目标 | ŷ = F + (δA + δB) |
| 训练、校准与选点 | 分支按各自方案拟合。合并时不新增损失或可训练权重。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · PCA 综述 |
| 灵感与出处 | 本项目固定的后处理对照。投影参考 [PCA（2016）](https://pubmed.ncbi.nlm.nih.gov/26953178/)。 |
| 设计性质 | 校正量组合。若分支重复校正相同误差，直接求和会过量。 |

**相关配置**　[PairGlobal](PairGlobal.md) · [Sub11](Sub11.md) · [MeanAB](MeanAB.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [MeanAB](MeanAB.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.685853 | 0.226148 | 0.918250 | 0.734110 | +0.010898 | +0.005249 |
| GSE90063 · 全测 | 0.651922 | 0.404316 | 0.902034 | 0.653236 | +0.026726 | +0.011086 |
| GSE211862 · 零测 | 0.651318 | 0.341768 | 0.810284 | 0.389427 | +0.004270 | +0.001902 |
| GSE211862 · 全测 | 0.807831 | 0.677296 | 0.936871 | 0.715557 | +0.002550 | +0.000213 |
| **四项等权平均** | **0.699231** | **0.412382** | **0.891860** | **0.623082** | **+0.011111** | **+0.004612** |

与 [MeanAB](MeanAB.md) 逐方向比较，在 48 个方向中，39 个更高、9 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[three_corrections/freeze.py](../implementation/three_corrections-freeze.md) · [three_corrections/score.py](../implementation/three_corrections-score.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `SumAB` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
