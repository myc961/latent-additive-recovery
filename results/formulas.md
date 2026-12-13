# 四项效应评分和六条简单基线

[首页](../README.md) · [分设置成绩](README.md) · [评分代码](../verify.py) · [单次分数](main.csv) · [基线分数](baselines.csv)

## 从细胞均值到单靶效应

以恢复 A 为例。对批次 b、基因 g，实测效应是 A 单靶测试细胞的平均表达减去同批训练对照的平均表达。预测效应也以同批训练对照为参照。冻结每个批次的预测后，用该批次目标测试细胞的数量占比加权。设这一数量为 $n_b$，批次预测效应为 $p_{bg}$。

$$
w_b=\frac{n_b}{\sum_j n_j},\qquad
y_g=\sum_b w_b\left(\bar{x}^{\,test}_{b,A,g}-\bar{x}^{\,train}_{b,Ctrl,g}\right),\qquad
p_g=\sum_b w_b p_{bg}.
$$

## 结果表的四列

| 指标 | 基因集合 H | 公式 | 评估内容 |
| --- | --- | --- | --- |
| ATE-Pearson ↑ | 全部 2,000 个评估基因 | r(H) | 各基因预测与实测变化的线性相关 |
| ATE-R² ↑ | 全部 2,000 个评估基因 | R²(H) | 预测误差相对恒定均值参照的改善 |
| Top20 Pearson ↑ | 实测绝对效应最大的 20 个基因 | r(H) | 强效基因的线性相关 |
| Top20 R² ↑ | 同一批 20 个基因 | R²(H) | 强效基因的相对误差改善 |

令 $\bar p_H$、$\bar y_H$ 分别表示预测与实测效应在 H 内的均值。两组基因都重新计算各自的均值。

**Pearson 相关系数**

$$
r(H)=\frac{\sum_{g\in H}(p_g-\bar p_H)(y_g-\bar y_H)}
{\sqrt{\sum_{g\in H}(p_g-\bar p_H)^2}\sqrt{\sum_{g\in H}(y_g-\bar y_H)^2}}.
$$

**预测决定系数**

$$
R^2(H)=1-\frac{\sum_{g\in H}(y_g-p_g)^2}{\sum_{g\in H}(y_g-\bar y_H)^2}.
$$

Pearson 高时，模型仍可能把效应普遍放大、缩小或平移。预测平方误差和超过分母时，R² 就会小于 0。这里的 R² 直接比较预测与实测值，评分前不重新拟合斜率或截距。

Top20 按实测效应绝对值稳定排序，保留末 20 个位置。评分时使用原有符号。选取只用于最终评分。中心化平方和不超过 1e−20 视为零，预测或实测恒定时 Pearson 无定义，实测恒定时 R² 无定义。网页记为「—」，CSV 留空。

## 六条简单基线

M(K) 代表条件 K 的同批训练细胞均值向量。令 u = M(AB) − M(B)，v = M(AC) − M(C)，t = M(ABC) − M(BC)。各向量先按批次计算，随后按前述权重合并。

| 基线与代码名称 | 预测 A 的效应 | 适用设置 |
| --- | --- | --- |
| 训练条件平均效应 · TrainMean | 各可见非对照训练条件的 M(K) − M(Ctrl) 等权平均 | 零测、全测 |
| 双靶减搭档 · PartnerSubtraction | (u + v) / 2 | 零测、全测 |
| 三靶减双靶 · TripleMinusPair | t | 零测、全测 |
| 三靶校正 · TripleCorrection | u + v − t | 零测、全测 |
| 零效应 · Zero | 全部为 0 | 零测、全测 |
| 可见单靶训练均值 · ObservedFullMean | M(A) − M(Ctrl) | 仅全测 |

## 如何从单次评分得到首页数字

每个方向单独评分，再在同一方向对六个种子取均值。对组内 A、B、C 三个方向等权平均，最后对同一设置的四组等权平均。固定基线只计一次。四设置总分对两个数据集的零测、全测等权平均。若组成分数无定义，相应均值留空。所有差值均用取整前的分数计算。

[数据和划分](../protocol/README.md) · [原项目固定版本的基线实现](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a/baselines) · [本项目的逐基因基线向量](baseline-vectors.npz)
