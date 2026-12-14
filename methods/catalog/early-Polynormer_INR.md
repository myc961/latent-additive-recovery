# Polynormer_INR · 早期试验

[配置索引](README.md) · [同类比较](group-early.md) · [分数总表](../../results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

**早期初筛 · 1 个种子**　检验 Polynormer 融合后能否继续减少逐基因偏差。

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结 LatentAdditive 与 Polynormer 分支，单训校正头。 |
| 模块与开关 | 八条件标签图 → 两层局部乘性注意力 → 单头全图线性注意力。冻结后接正弦校正头。 |
| 改动位置与计算 | 用主干预测和训练侧组合、对照统计生成 10 维特征，拼接 6 维基因嵌入预测残差。 |
| 计算式或目标 | ŷ = F + s·INR(x, 基因编号)，F 为融合主干预测 |
| 训练、校准与选点 | 按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。固定主干后用可见单靶的尺度归一化 MSE 训练校正头，按验证单靶 MSE 最低选点。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR、04 Polynormer |
| 灵感与出处 | [Polynormer（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) |
| 设计性质 | 两阶段组合 |

**相关配置**　[Polynormer](early-Polynormer.md) · [INR](INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Polynormer](early-Polynormer.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.684007 | 0.201054 | 0.916730 | 0.649608 | +0.004318 | +0.006589 |
| GSE90063 · 全测 | 0.647072 | 0.402416 | 0.896076 | 0.635953 | +0.020089 | +0.023062 |
| GSE211862 · 零测 | 0.632400 | 0.120119 | 0.792676 | 0.009887 | −0.005707 | −0.001243 |
| GSE211862 · 全测 | 0.808011 | 0.676555 | 0.940041 | 0.708758 | +0.001627 | +0.003341 |
| **四项等权平均** | **0.692872** | **0.350036** | **0.886381** | **0.501052** | **+0.005082** | **+0.007937** |

与 [Polynormer](early-Polynormer.md) 逐方向比较，在 48 个方向中，36 个更高、12 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[图网络与PMAE消融/model.py](../implementation/early-graph-model.md) · [图网络与PMAE消融/calibrate.py](../implementation/early-graph-calibrate.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `Polynormer_INR` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
