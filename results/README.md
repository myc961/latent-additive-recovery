# 逐组合、逐靶与逐种子结果

[九项方案及组合对照](../methods/cts/results.md) · [本轮逐方向得分](../methods/cts/by_direction.csv) · [模块的论文来源](../methods/cts/README.md)

下表保留第一阶段的结果。

[首页](../README.md) · [上周 31 种方法与周末用途](../README.md#previous-31) · [上周原始精度](previous-31/scores-summary.csv) · [指标和基线](formulas.md) · [复算方法](../VERIFICATION.md) · [消融实验](ablations.md) · [完整探索记录](exploration/README.md)

| 设置 | 组合 1 | 组合 2 | 组合 3 | 组合 4 | 图表 |
| --- | --- | --- | --- | --- | --- |
| GSE90063 · 零测 | [第 1 组](GSE90063-zero.md#panel1) | [第 2 组](GSE90063-zero.md#panel2) | [第 3 组](GSE90063-zero.md#panel3) | [第 4 组](GSE90063-zero.md#panel4) | [预测和曲线](../learning-curves/GSE90063-zero.md) |
| GSE90063 · 全测 | [第 1 组](GSE90063-full.md#panel1) | [第 2 组](GSE90063-full.md#panel2) | [第 3 组](GSE90063-full.md#panel3) | [第 4 组](GSE90063-full.md#panel4) | [预测和曲线](../learning-curves/GSE90063-full.md) |
| GSE211862 · 零测 | [第 1 组](GSE211862-zero.md#panel1) | [第 2 组](GSE211862-zero.md#panel2) | [第 3 组](GSE211862-zero.md#panel3) | [第 4 组](GSE211862-zero.md#panel4) | [预测和曲线](../learning-curves/GSE211862-zero.md) |
| GSE211862 · 全测 | [第 1 组](GSE211862-full.md#panel1) | [第 2 组](GSE211862-full.md#panel2) | [第 3 组](GSE211862-full.md#panel3) | [第 4 组](GSE211862-full.md#panel4) | [预测和曲线](../learning-curves/GSE211862-full.md) |

## 原始精度记录

| 范围 | 记录数 | 文件 |
| --- | ---: | --- |
| 四设置下的模型与基线均分 | 38 | [scores-summary.csv](scores-summary.csv) |
| 每组三个靶点的平均分 | 152 | [scores-per-triplet.csv](scores-per-triplet.csv) |
| 逐靶点均分及目标细胞数 | 456 | [scores-per-target.csv](scores-per-target.csv) |
| 主模型逐个随机种子 | 1152 | [main.csv](main.csv) |
| 固定基线逐方向 | 264 | [baselines.csv](baselines.csv) |
| 固定基线分设置 | 22 | [baseline-means.csv](baseline-means.csv) |

六个种子使用同一数据划分。零测和全测的测试细胞不同。每个方向只用自身可见的信息和同批次训练对照。方向间可能共用靶点、细胞和基因。主模型逐种子结果中每条记录都有对应的 [2,000 维效应向量](../gallery/effects.npz)。[基线向量](baseline-vectors.npz) 按协议、组、数据集、目标与方法索引。

## 校准记录

- [微调选点与证据权重](parameters/mean_calibration-weights.csv) 中按 method 筛选 Tune001。w_B 指校正后的模型候选，w_S 只在全测时存在。
- [同批训练对照偏移的扣除比例](parameters/paired_anchor-coefficients.csv) 与 [条件子空间的收缩系数](parameters/subspace-fit.csv) 对应 SumABC 的前两个组成部分。后者取 Sub11。
- [前八个表达方向和其余方向的平均权重](parameters/cell_modes-weight_means.csv) 对应 CellFMPT。
- [四种方法的算法实现](../methods/README.md) · [逐折校准系数](../methods/coefficients.csv) · [Word 方法总表](method-report.docx)
