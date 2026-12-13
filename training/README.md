# 从原始数据到单折核验

| 目的 | 入口 | 范围 |
|---|---|---|
| 检查本次报告的分数 | [compare_fold.py](compare_fold.py) | 离线复算四种方法，支持全部 48 个方向和 6 个种子 |
| 用原始细胞重训 Base | [31 法仓库固定版](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a) | 以下命令演示 GSE90063 第 1 组 Stat3 的零测、全测，原入口固定种子 1905 |
| 核验三个改动的计算 | [方法实现](../methods/) | 提供模块及存档样例的组合重算。尚无覆盖六种子和全部改动的端到端重训命令 |

## 1　先复算存档

在本仓库根目录用 Python 和 NumPy 运行。脚本校验 [效应向量](../gallery/effects.npz)、基因顺序和 [逐次结果](../results/main.csv)，再列出所选方向的四项分数。参数取值见[方向索引](../gallery/directions.csv)。

```bash
python training/compare_fold.py --dataset GSE90063 --budget zero --panel 1 --target Stat3 --seed 1905
python training/compare_fold.py --dataset GSE211862 --budget full --panel 1 --target Myod1 --seed 42
python methods/replay.py
```

## 2　取得冻结数据流程

在本仓库的上一级目录执行，将两份仓库并排放置。建议另建 Python 环境。安装依赖、获取 GEO 数据和拉取上游源码需要联网。使用 GPU 需安装匹配的 PyTorch CUDA 构建。

```bash
git clone https://github.com/myc961/triplet-single-target-recovery-31.git triplet31
cd triplet31
git checkout --detach 242a016964e19dfebd79205663b4f61af85b877a
python -m pip install -r protocol/requirements.txt -r training/requirements.txt
python protocol/prepare.py --verify
python protocol/verify_full.py
python protocol/fetch.py --dataset GSE90063 --out work/geo
python protocol/fetch.py --dataset GSE211862 --out work/geo
python protocol/prepare.py --raw work/geo --out work --panel 1
python protocol/prepare.py --raw work/geo --out work --panel 2
python protocol/prepare.py --raw work/geo --out work --panel 3
python protocol/prepare.py --raw work/geo --out work --panel 4
python training/experiments/zero_round_1/prepare.py
python training/experiments/full/prepare.py
python protocol/verify_full.py --rebuilt training/experiments/full
python training/fetch_sources.py --methods LatentAdditive --to upstream
```

[冻结协议](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a/protocol)规定样本、标签、评估基因与划分。零测时目标单靶不进训练或验证，只在固定测试子集评分，采用 `paired_vectors.npz`。全测对所有条件按约 70% / 15% / 15% 划分，目标单靶也参与训练与验证。两个协议的测试集不同。

## 3　重训原版单折并对照

仍在 `triplet31` 根目录运行。第一条只检查零测输入。下面两条各启动一次拟合。全测示例使用 GPU，可将 `cuda` 换成 `cpu`。保留默认输出目录。

```bash
python training/run.py --panel work/panel1 --case GSE90063_Stat3 --method LatentAdditive --budget zero --upstream upstream --out runs --check
python training/run.py --panel work/panel1 --case GSE90063_Stat3 --method LatentAdditive --budget zero --upstream upstream --out runs
python training/experiments/full/table_jobs/run_latent.py --fold panel1__GSE90063_Stat3 --device cuda
```

切回**本仓库根目录**，执行以下命令。程序只读新结果，先核对按序排列的实测效应，全测还核对基因名、批次顺序并按各批目标测试细胞数加权。零测的配对文件没有基因名，因此仅能核对实测向量顺序。出现差异时会报告新分数减存档分数及预测向量最大绝对差，不覆盖原表。

```bash
python training/compare_fold.py --budget zero --triplet31 ../triplet31
python training/compare_fold.py --budget full --triplet31 ../triplet31
```

## 4　六个种子和适配边界

沿用 [PerturBench](https://github.com/altoslabs/perturbench/tree/c84038bc1ea409aa54f3832cfa6f34f5059adf0c) 的 LatentAdditive 编解码模块及重建损失。[零测](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/training/latent.py) 与 [全测](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/training/experiments/full/table_jobs/run_latent.py) 适配器负责将三靶标签编码为三列可同时启用的指示量，配对同批训练对照，并在测试时汇总相对对照的表达变化。

| 项目 | Base 的设置 |
|---|---|
| 初始化 | 1905 沿用原运行，另有 1906、1907、42、314、2718。固定细胞划分，逐种子算分后等权平均 |
| 网络 | 两层，编码和解码宽度 128，潜空间 32，Dropout 0.1，输入批次协变量 |
| 优化 | Adam，学习率 0.0003，权重衰减 1e-8，批量 128。验证配对使用种子加 1 固定抽样 |
| 选点 | 保留验证重建误差最低的检查点。零测最多 2,500 轮，全测最多 500 轮。连续 50 轮无有效改善则停，全测重置耐心计数要求相对改善超过 0.2% |

追加运行使用 CUDA 和融合 Adam，原版零测 1905 使用 CPU。硬件与实现差异也可能影响结果，跨种子波动包含这部分影响。原入口固定种子，没有通用的 `--seed` 参数。

## 5　把 Base 接入改动模块

1. 从训练折读取同批对照、批次独热编码，按该折 `atoms` 顺序编码条件。将已加载最佳权重的模型置于评估模式，用 [group_prediction](../methods/neural.py) 计算各批、八个条件、2,000 个基因的组均值。保留批次轴，按折记录的顺序扣除同批训练对照均值。
2. [组合接口](../methods/kernels.py) 还需要其他分量。Tune001 需要微调预测与偏差项，SumABC 需要 PairGlobal、Sub11、Dual111，CellFMPT 需要分量矩阵与方向向量。新训练须从对应训练与验证数据重新计算这些输入和权重。只凭 Base 的测试向量无法恢复它们。
3. [样例代码](../methods/replay.py) 展示怎样按数据集、协议、组别、目标和种子匹配[权重记录](../methods/coefficients.csv)，并重组四个样例的十二条改动预测。冻结权重用于核验存档。新训练的实测测试效应仅用于最后评分。
