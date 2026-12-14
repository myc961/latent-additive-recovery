# Residual_Effect_INR · 早期试验

[配置索引](README.md) · [同类比较](group-early.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**早期初筛 · 1 个种子**　交互主干仍可能留下跨条件重复的逐基因误差。

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 Residual_Effect 主干，只更新坐标校正头。 |
| 模块与开关 | 交互投影与组均值损失 → 10 维特征投影 + 6 维基因嵌入 → 正弦网络修正残差。 |
| 改动位置与计算 | 冻结已选主干 F，用训练侧预测、组合与对照特征估计校正量。s 为训练残差的均方根尺度。 |
| 计算式或目标 | ŷ = F + s·INR(x, 基因编号) |
| 训练、校准与选点 | 逐细胞重建损失加 0.2 倍组均值平方误差，按验证重建 MSE 最低选点。固定主干后用可见单靶的尺度归一化 MSE 训练校正头，按验证单靶 MSE 最低选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR<br>🟧 本轮新增 · AttentionPert、OCCAM |
| 灵感与出处 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) |
| 设计性质 | 两阶段组合 |

**相关配置**　[Residual](early-Residual.md) · [Effect](Effect.md) · [INR](INR.md) · [Residual_Effect](early-Residual_Effect.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Residual_Effect](early-Residual_Effect.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.687165 | 0.225401 | 0.917648 | 0.739000 | +0.007476 | +0.013305 |
| GSE90063 · 全测 | 0.648256 | 0.402122 | 0.897028 | 0.647745 | +0.021273 | +0.020978 |
| GSE211862 · 零测 | 0.633196 | 0.362236 | 0.795346 | 0.379236 | −0.004911 | +0.001216 |
| GSE211862 · 全测 | 0.808707 | 0.678518 | 0.938367 | 0.695676 | +0.002323 | +0.002286 |
| **四项等权平均** | **0.694331** | **0.417069** | **0.887097** | **0.615414** | **+0.006540** | **+0.009446** |

与 [Residual_Effect](early-Residual_Effect.md) 逐方向比较，在 48 个方向中，37 个更高、11 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[三模块联合消融/calibrate.py](../implementation/early-joint-calibrate.md) · [三模块联合消融/model.py](../implementation/early-joint-model.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `Residual_Effect_INR` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
