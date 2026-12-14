# Sub00 · 条件间变异

[配置索引](README.md) · [同类比较](group-subspace.md) · [分数总表](../../results/exploration/README.md) · [评价公式](../../results/formulas.md)

**主表 · 6 个种子**　能否利用条件之间的平均表达差异，分别校准预测方向与幅度？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 原版主干，仅使用本折预测。 |
| 模块与开关 | 中心 c 取零向量。所有方向共用一个比例。 |
| 改动位置与计算 | 直接对 F−c 进行一维缩放。零测代理校准从支持中排除代理单靶。 |
| 计算式或目标 | ŷ = c + a(F−c) |
| 训练、校准与选点 | 按可见单靶验证平方误差求共享缩放，每个系数限制在 [0,1]，分母为零取 1。 |
| [文献来源](../origins.md) | 项目设计 · 该项未单列新的外部依据 |
| 灵感与出处 | 中心选择、收缩规则和对照均为本项目设计。 |
| 设计性质 | 单系数对照。 |

**相关配置**　[LatentAdditive (Base)](Base.md)

## 实验结果

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.674956 | 0.184149 | 0.915879 | 0.726691 | −0.000000 |
| GSE90063 · 全测 | 0.625197 | 0.371051 | 0.897696 | 0.629480 | −0.000000 |
| GSE211862 · 零测 | 0.647048 | 0.355269 | 0.810525 | 0.394858 | +0.000000 |
| GSE211862 · 全测 | 0.805282 | 0.674975 | 0.933607 | 0.713577 | −0.000000 |
| **四项等权平均** | **0.688120** | **0.396361** | **0.889427** | **0.616152** | **−0.000000** |

与 [LatentAdditive (Base)](Base.md) 逐方向比较，在 48 个方向中，0 个更高、0 个更低、48 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[subspace/calibration.py](../implementation/subspace-calibration.md) · [subspace/evaluate.py](../implementation/subspace-evaluate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [GSE90063 · 零测](../../results/exploration/targets/GSE90063-zero.csv) · [GSE90063 · 全测](../../results/exploration/targets/GSE90063-full.csv) · [GSE211862 · 零测](../../results/exploration/targets/GSE211862-zero.csv) · [GSE211862 · 全测](../../results/exploration/targets/GSE211862-full.csv)

原始分数表按 `Sub00` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
