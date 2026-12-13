# 实测与预测的单靶效应

[项目首页](../README.md) · [训练与验证曲线](../learning-curves/README.md) · [还原方向及细胞数](directions.csv) · [逐种子分数](../results/main.csv)

两个数据集各有四组三靶。每组分别还原其中一个靶点，轮换三次。每张图三行对应三个还原方向，四列依次为原版 LatentAdditive、Tune001、SumABC、CellFMPT。点击组号可直接查看大图。

| 数据集 | 测量协议与逐靶明细 | 第 1 组 | 第 2 组 | 第 3 组 | 第 4 组 |
|---|---|---|---|---|---|
| GSE90063 | [零测](GSE90063-zero.md) | [第 1 组](plots/GSE90063-zero-p1.png) | [第 2 组](plots/GSE90063-zero-p2.png) | [第 3 组](plots/GSE90063-zero-p3.png) | [第 4 组](plots/GSE90063-zero-p4.png) |
| GSE90063 | [全测](GSE90063-full.md) | [第 1 组](plots/GSE90063-full-p1.png) | [第 2 组](plots/GSE90063-full-p2.png) | [第 3 组](plots/GSE90063-full-p3.png) | [第 4 组](plots/GSE90063-full-p4.png) |
| GSE211862 | [零测](GSE211862-zero.md) | [第 1 组](plots/GSE211862-zero-p1.png) | [第 2 组](plots/GSE211862-zero-p2.png) | [第 3 组](plots/GSE211862-zero-p3.png) | [第 4 组](plots/GSE211862-zero-p4.png) |
| GSE211862 | [全测](GSE211862-full.md) | [第 1 组](plots/GSE211862-full-p1.png) | [第 2 组](plots/GSE211862-full-p2.png) | [第 3 组](plots/GSE211862-full-p3.png) | [第 4 组](plots/GSE211862-full-p4.png) |

## 如何读图

- 横轴为实测效应，纵轴为预测效应。虚线代表两者相等，每个面板同时显示六个种子的预测。横纵轴使用同样的量纲，同一数据集的同一靶点在各组、两套协议与四个方法之间共用范围。不同靶点的坐标范围可不同。
- 每个六边形按对数色标显示计数。每幅子图有 12,000 个基因与种子的配对，来自 6 次预测和同一份 2,000 基因的实测向量。每次使用同一批留出细胞。这里没有 12,000 个独立细胞或生物学重复。
- 每组标注的 n 为对应单靶测试细胞数。零测与全测的测试子集不同，跨协议差值同时受到测试细胞组成变化的影响。
- 标注分数先按种子计算再等权平均。ATE 使用该方向全部基因，Top20 依据同一实测向量的绝对值选取 20 个基因。预测方向相近时，偏移或幅度误差仍可能导致 R² 低于零。

## 复算四项指标与重绘

使用 Python 3.11、NumPy 1.24.3、Matplotlib 3.7.2 生成本版图表。仅核对分数需要 NumPy。在仓库根目录运行以下命令。

```bash
python gallery/replay.py
python gallery/replay.py --render gallery/plots
```

第一条命令检查归档摘要、基因顺序、三靶轮换与 1,152 行模型结果。它独立计算出 4,608 个指标，与 [main.csv](../results/main.csv) 比较，要求每项绝对误差小于 1e-9。第二条命令在通过相同核查后重绘 16 张拼图。可将输出目录换成新的路径。两条命令都从已保存的向量开始，无需重新训练或下载单细胞矩阵。

| [effects.npz](effects.npz) 内的键 | 形状 | 对应含义 |
|---|---|---|
| genes | 48 × 2,000 | 该方向的基因名称和顺序 |
| truth | 48 × 2,000 | 该方向测试集实测平均扰动效应 |
| predictions | 48 × 4 × 6 × 2,000 | 方向、方法、种子、基因 |
| methods | 4 | Base、Tune001、SumABC、CellFMPT |
| seeds | 6 | 1905、1906、1907、42、314、2718 |

[方向索引](directions.csv)中的 `truth_row` 从 0 开始，标识归档前三个数组的第一维。结合数据集、协议、组号、恢复靶点定位方向。不同方向的基因面板可能不相同。以下代码示例定位 GSE90063 第一组的 Stat3 零测和 Tune001 在 1905 种子下的结果。

```python
import csv
import numpy as np

with open("gallery/directions.csv", encoding="utf-8") as f:
    row = next(r for r in csv.DictReader(f)
               if (r["dataset"], r["budget"], r["panel"], r["target"])
               == ("GSE90063", "zero", "1", "Stat3"))
i = int(row["truth_row"])
with np.load("gallery/effects.npz", allow_pickle=False) as z:
    m = z["methods"].tolist().index("Tune001")
    s = z["seeds"].tolist().index(1905)
    y, p = z["truth"][i], z["predictions"][i, m, s]
    print(round(np.corrcoef(y, p)[0, 1], 6))  # 0.618926
```

单个种子示例与图中该位置的六种子均值采用不同的汇总范围。全部图表使用保存的群体效应向量，不含逐细胞表达矩阵、细胞条码或训练权重。
