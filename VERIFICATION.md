# 复算与重训的范围

[首页](README.md) · [实验设计](protocol/README.md) · [指标公式](results/formulas.md) · [原始数据和单折重训](training/README.md) · [方法实现](methods/README.md)

## 首先核验评分表

在项目根目录用 Python 3.10 或更新版本运行。安装 NumPy 后，以下核验均可在 CPU 离线执行。命令读取本次存档，不更新模型参数。

```bash
python -m pip install -r requirements.txt
python verify.py
python gallery/replay.py
python learning-curves/redraw.py --check
python methods/replay.py
python training/compare_fold.py --dataset GSE90063 --budget zero --panel 1 --target Stat3 --seed 1905
```

| 范围 | 输入与核对内容 | 局限 |
| --- | --- | --- |
| [四个主方案](results/main.csv) | 核对 [48 个方向](protocol/folds.csv)、六个种子、1,152 对预测与真值向量。每对重算四项指标，再核对逐靶、三靶和设置均分 | 恢复的是群体效应，不能比较单个细胞的真实反事实 |
| [固定基线](results/baselines.csv) | 从向量重算零测五类、全测六类，共 264 条。基线和主表实测向量逐元素对照 | 无需神经网络训练 |
| [192 个完整配置](results/exploration/README.md) | 从 55,296 条逐方向评分复算 5,760 行种子记录、960 行汇总及相对原版差值 | 其中另外 188 个配置只提供分数，缺少逐基因向量 |
| [42 个补充配置](results/exploration/supplement.md) | 另列原始精度的单种子、三种子与仅全测分数 | 不纳入 192 项统一复算，不补推缺失的设置 |
| [训练与验证](learning-curves/README.md) | 按 288 个方向与种子配对核对三个训练阶段的 864 条轨迹，合计 53,505 个逐步观测 | 选点与早停记录无法单独证明收敛 |
| [三项改动](methods/README.md) | 读取四个真实样例的中间量，重算三个方案的 12 条最终效应向量 | 只检查组合的最后一步 |

评分核验见 [verify.py](verify.py)。浮点分数的绝对误差要求小于 1e−9，无定义值需匹配。核验比较未取整记录，网页和图上的数值仅用于展示。每份效应向量都有 2,000 个基因，向量文件只含聚合结果与核验信息。

## 可选的图表重绘与模块测试

重绘需要 Matplotlib 与 Pillow，训练图使用 DejaVu Sans 字体。最后一条合成数据单元测试另需 PyTorch，测试数组不计入任何评分。

```bash
python -m pip install matplotlib pillow
python gallery/replay.py --render local/plots
python learning-curves/redraw.py --output local/curves
python methods/check_kernels.py
```

## 与之前的 31 法项目如何对照

[冻结版本](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a)提供数据准备和原版训练入口。此前原版的四项结果对应种子 1905。本次原版对 1905、1906、1907、42、314、2718 等权平均。应选择 [按种子记录](results/exploration/by-seed.csv)中的 Base、1905 与旧表对照。

本项目未打包逐细胞表达矩阵、原始权重或所有历史配置的训练环境。可以从原始数据重训原版示例并核验改动模块，目前没有覆盖全部改动和全部种子的端到端重训命令。选择配置时反复查看了相同测试集上的结果。独立数据验证仍需另行开展。

## 旧版和本版的原版分数对照

[上次发布的汇总表](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/scores-summary.csv)与本次 Base 在种子 1905 下的四项指标逐设置核对，16 个数的差异均小于 1e−9。表中分数列展示 ATE-Pearson。历史零测种子 1905 使用 CPU，后续追加计算使用 GPU。跨种子波动也可能含有硬件与优化器实现的影响。

| 设置 | 旧版 | 本版 1905 | 本版六种子均分 | 四项指标核对通过数 |
| --- | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.679689 | 0.679689 | 0.674956 | 4 / 4 |
| GSE90063 · 全测 | 0.626983 | 0.626983 | 0.625197 | 4 / 4 |
| GSE211862 · 零测 | 0.638107 | 0.638107 | 0.647048 | 4 / 4 |
| GSE211862 · 全测 | 0.806384 | 0.806384 | 0.805282 | 4 / 4 |

## 配置说明与配对分差

在仓库根目录执行以下命令。只需 Python 标准库。

```bash
python methods/catalog/check.py
```

程序从已有分数核对 [234 项说明](methods/catalog/README.md)和 1,164 行设置及汇总结果。58,848 条唯一方向与种子记录由主表 55,296 条、单种子 1,248 条、三种子 2,016 条和仅全测 288 条组成。单种子文件内重复的原版先核对再去重。每个对照只取与本项相同的数据集、测量协议、三靶组、目标及种子。程序同时检查 176 个[源代码片段](methods/implementation/README.md)与清单指纹是否一致。指纹检查只能验证片段内容与清单一致，不能替代源代码评审或端到端重训。

## P、R、S 七项消融

在仓库根目录运行 `python -B methods/prs/check.py`，只需 Python 标准库。校验[逐方向与种子评分](methods/prs/scores.csv)、[汇总](methods/prs/summary.csv)和[实现节选](methods/prs/implementation.md)的 SHA-256，按[原 48 折](protocol/folds.csv)核对各设置、目标与种子。另与历史结果逐一比较复用的 288 条原版记录，复算 2,304 条记录的均分、相对原版分差、改善方向计数、12 个单开关对照和 3 个平均边际变化。

[本轮说明](methods/prs/README.md)与[原 234 项](methods/catalog/README.md)分开统计。脚本从保存的分数复算汇总，不能替代从原始细胞重训，也未从逐基因向量重算七项分数。

<a id="cts"></a>

## CellFMPT、Tune001 与 S 组合消融

在仓库根目录运行 `python -B methods/cts/check.py`。脚本仅用 Python 标准库。依据[划分表](protocol/folds.csv)核对 2,592 条[逐次评分](methods/cts/scores.csv)，与第一阶段和 P、R、S 归档交叉核验 1,440 条既有评分，重新汇总四项指标、配对增量与改善方向数，并核查[训练选点](methods/cts/curves.md)。本轮有 4 × 48 × 6 = 1,152 条组合评分。脚本从单次分数复算汇总，未包括重新训练和从逐基因预测重算分数。

[论文来源与设计](methods/cts/README.md) · [测试结果](methods/cts/results.md) · [逐阶段曲线](methods/cts/curves.md)
