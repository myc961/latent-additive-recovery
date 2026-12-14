# LatentAdditive · 从三靶组合恢复单靶效应

[**上周 31 种方法评分表与周末用途**](#previous-31) · [**🟦 上周沿用 · 🟧 本轮新增｜论文与改动对照**](methods/origins.md) · [强化学习与预训练](methods/origins.md#training) · [234 项来源标记](methods/catalog/origins.csv)

[本轮逐靶成绩](methods/cts/by_direction.csv) · [第一阶段逐靶成绩](results/README.md) · [第一阶段预测与训练曲线](learning-curves/README.md) · [消融实验](results/ablations.md) · [历史配置](results/exploration/README.md) · [数据划分](protocol/README.md) · [复算](VERIFICATION.md) · [第一阶段 Word 总表](results/method-report.docx)

[模块组合与论文来源](methods/modules.md) · [234 项配置详解](methods/catalog/README.md) · [实验代码节选](methods/implementation/README.md)

[**P、R、S 设计与七项消融**](methods/prs/README.md) · [**29 类改动的文献出处与创新点**](methods/provenance.md)

[**CellFMPT、Tune001、S 的论文出处与设计**](methods/cts/README.md) · [**四种组合消融**](methods/cts/results.md) · [**训练损失与验证曲线**](methods/cts/curves.md)

## 评分总表

在两个数据集各选四组三靶，每组轮流恢复 A、B 和 C。**CellFMPT ＋ Tune001 的平均 ATE-Pearson 为 0.703719，比原版高 0.015599，比 Tune001 高 0.001448。** 与 Tune001 比，GSE90063 全测下降 0.001945，其余三项提高。在此组合上再加 S，四项均分下降 0.000698。[按场景查看配对结果](methods/cts/results.md)

这里的 C 是按组内变异分别融合预测的 CellFMPT，T 是群体微调与校准方案 Tune001，S 是共享与特异修正分支。三者均为项目配置。[原论文分别启发了哪一步？](methods/cts/README.md)

### ATE-Pearson ↑ · 每折 2,000 个基因

🟦 **上周沿用** · 数字对应[上周 31 篇论文](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a)。🟧 **本轮新增** · 清单外的参考依据。表中只标改动的来源，公共主干 11 只标一次。[混合来源示例与归类规则](methods/origins.md)

| 方法或基线 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | 相对原版 | 参考来源 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [CellFMPT ＋ Tune001](methods/cts/results.md#design) | 0.692551 | 0.652632 | 0.656701 | 0.812992 | 0.703719 | +0.015599 | 🟧 |
| [CellFMPT ＋ Tune001 ＋ S](methods/cts/results.md#design) | 0.691167 | 0.652263 | 0.656094 | 0.812561 | 0.703021 | +0.014901 | 🟧 |
| [Tune001](methods/Tune001.md) | 0.691130 | 0.654577 | 0.652615 | 0.810762 | 0.702271 | +0.014151 | 🟧 |
| [Tune001 ＋ S](methods/cts/results.md#design) | 0.689767 | 0.654201 | 0.651432 | 0.810056 | 0.701364 | +0.013244 | 🟧 |
| [SumABC](methods/SumABC.md) | 0.686366 | 0.653615 | 0.652990 | 0.808072 | 0.700261 | +0.012140 | 🟧 |
| [CellFMPT ＋ S](methods/cts/results.md#design) | 0.685760 | 0.648511 | 0.653429 | 0.811973 | 0.699918 | +0.011798 | 🟧 |
| [CellFMPT](methods/CellFMPT.md) | 0.678271 | 0.638109 | 0.654915 | 0.812737 | 0.696008 | +0.007887 | 🟧 |
| [S](methods/prs/README.md#s-共享与特异效应) | 0.683290 | 0.645202 | 0.644510 | 0.807310 | 0.695078 | +0.006957 | 🟧 间接 |
| [LatentAdditive](methods/Base.md) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | 参照 | 🟦 11 |
| 训练条件平均效应 | 0.632084 | 0.585246 | 0.406495 | 0.447598 | 0.517856 |  | — |
| 双靶减搭档 | 0.176190 | 0.163275 | 0.558353 | 0.548352 | 0.361542 |  | — |
| 三靶校正 | 0.136500 | 0.119930 | 0.518263 | 0.509715 | 0.321102 |  | — |
| 三靶减双靶 | −0.039530 | −0.025973 | 0.444668 | 0.436118 | 0.203821 |  | — |
| 可见单靶训练均值 | 不适用 | 0.621186 | 不适用 | 0.811095 | 不适用 |  | — |
| 零效应 | — | — | — | — | — |  | — |

上表列出本轮九项对照，按四项平均分降序排列，最后六行是固定基线。展开后的各表将九项模型按该设置的 ATE-Pearson 降序排列，基线另列于表尾。每个还原方向先对六个随机种子的分数取平均，每组再对三个目标取平均，最后对四组等权平均。基线无需重复拟合。差值由未取整的分数计算。零效应预测恒为零，Pearson 无定义，记为「—」。

<details>
<summary><strong>展开全部四项指标和基线</strong>　ATE-Pearson、ATE-R²、Top20 Pearson、Top20 R²</summary>

#### [GSE90063 · 零测](results/GSE90063-zero.md)

| 方法或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [CellFMPT ＋ Tune001](methods/cts/results.md#design) | 0.692551 | 0.216073 | 0.920535 | 0.741277 |
| [CellFMPT ＋ Tune001 ＋ S](methods/cts/results.md#design) | 0.691167 | 0.211982 | 0.920344 | 0.740693 |
| [Tune001](methods/Tune001.md) | 0.691130 | 0.197355 | 0.918944 | 0.728409 |
| [Tune001 ＋ S](methods/cts/results.md#design) | 0.689767 | 0.192986 | 0.918896 | 0.728107 |
| [SumABC](methods/SumABC.md) | 0.686366 | 0.216919 | 0.918465 | 0.734526 |
| [CellFMPT ＋ S](methods/cts/results.md#design) | 0.685760 | 0.207254 | 0.920014 | 0.740410 |
| [S](methods/prs/README.md#s-共享与特异效应) | 0.683290 | 0.175106 | 0.917546 | 0.722380 |
| [CellFMPT](methods/CellFMPT.md) | 0.678271 | 0.192724 | 0.918498 | 0.737738 |
| [LatentAdditive](methods/Base.md) | 0.674956 | 0.158023 | 0.915879 | 0.720587 |
| 训练条件平均效应 | 0.632084 | −0.140111 | 0.904821 | 0.662300 |
| 双靶减搭档 | 0.176190 | −1.045752 | 0.644470 | 0.376325 |
| 三靶校正 | 0.136500 | −13.108274 | 0.568074 | −2.301454 |
| 三靶减双靶 | −0.039530 | −8.606235 | −0.224433 | −2.944869 |
| 零效应 | — | −0.037748 | — | −0.227270 |

#### [GSE90063 · 全测](results/GSE90063-full.md)

| 方法或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [Tune001](methods/Tune001.md) | 0.654577 | 0.411072 | 0.897403 | 0.665671 |
| [Tune001 ＋ S](methods/cts/results.md#design) | 0.654201 | 0.410283 | 0.897243 | 0.668355 |
| [SumABC](methods/SumABC.md) | 0.653615 | 0.406654 | 0.900405 | 0.656355 |
| [CellFMPT ＋ Tune001](methods/cts/results.md#design) | 0.652632 | 0.404515 | 0.897887 | 0.659584 |
| [CellFMPT ＋ Tune001 ＋ S](methods/cts/results.md#design) | 0.652263 | 0.403616 | 0.897114 | 0.662603 |
| [CellFMPT ＋ S](methods/cts/results.md#design) | 0.648511 | 0.398247 | 0.897499 | 0.660507 |
| [S](methods/prs/README.md#s-共享与特异效应) | 0.645202 | 0.399336 | 0.898232 | 0.655760 |
| [CellFMPT](methods/CellFMPT.md) | 0.638109 | 0.383710 | 0.898360 | 0.652671 |
| [LatentAdditive](methods/Base.md) | 0.625197 | 0.368748 | 0.897696 | 0.644114 |
| 可见单靶训练均值 | 0.621186 | 0.350298 | 0.869718 | 0.651166 |
| 训练条件平均效应 | 0.585246 | 0.119293 | 0.844148 | 0.658458 |
| 双靶减搭档 | 0.163275 | −0.652599 | 0.436598 | 0.100400 |
| 三靶校正 | 0.119930 | −8.115820 | 0.467186 | −1.432607 |
| 三靶减双靶 | −0.025973 | −5.336829 | −0.198212 | −2.350569 |
| 零效应 | — | −0.060139 | — | −0.483107 |

#### [GSE211862 · 零测](results/GSE211862-zero.md)

| 方法或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [CellFMPT ＋ Tune001](methods/cts/results.md#design) | 0.656701 | 0.367386 | 0.830300 | 0.419276 |
| [CellFMPT ＋ Tune001 ＋ S](methods/cts/results.md#design) | 0.656094 | 0.365489 | 0.829845 | 0.416899 |
| [CellFMPT](methods/CellFMPT.md) | 0.654915 | 0.362593 | 0.826134 | 0.401213 |
| [CellFMPT ＋ S](methods/cts/results.md#design) | 0.653429 | 0.360971 | 0.826273 | 0.402581 |
| [SumABC](methods/SumABC.md) | 0.652990 | 0.348244 | 0.812162 | 0.399870 |
| [Tune001](methods/Tune001.md) | 0.652615 | 0.370999 | 0.816852 | 0.408956 |
| [Tune001 ＋ S](methods/cts/results.md#design) | 0.651432 | 0.368646 | 0.815471 | 0.405259 |
| [LatentAdditive](methods/Base.md) | 0.647048 | 0.350221 | 0.810525 | 0.395983 |
| [S](methods/prs/README.md#s-共享与特异效应) | 0.644510 | 0.348612 | 0.809755 | 0.395878 |
| 双靶减搭档 | 0.558353 | 0.226082 | 0.662218 | 0.318596 |
| 三靶校正 | 0.518263 | −0.690420 | 0.624765 | 0.216338 |
| 三靶减双靶 | 0.444668 | −0.130746 | 0.612004 | 0.013022 |
| 训练条件平均效应 | 0.406495 | −2.640727 | 0.637065 | −1.403362 |
| 零效应 | — | −0.133910 | — | −0.948300 |

#### [GSE211862 · 全测](results/GSE211862-full.md)

| 方法或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [CellFMPT ＋ Tune001](methods/cts/results.md#design) | 0.812992 | 0.685952 | 0.934030 | 0.709785 |
| [CellFMPT](methods/CellFMPT.md) | 0.812737 | 0.685730 | 0.933785 | 0.709143 |
| [CellFMPT ＋ Tune001 ＋ S](methods/cts/results.md#design) | 0.812561 | 0.685447 | 0.934173 | 0.708857 |
| [CellFMPT ＋ S](methods/cts/results.md#design) | 0.811973 | 0.684872 | 0.934426 | 0.709518 |
| [Tune001](methods/Tune001.md) | 0.810762 | 0.682810 | 0.938962 | 0.725583 |
| [Tune001 ＋ S](methods/cts/results.md#design) | 0.810056 | 0.681865 | 0.939328 | 0.725562 |
| [SumABC](methods/SumABC.md) | 0.808072 | 0.675131 | 0.937799 | 0.719690 |
| [S](methods/prs/README.md#s-共享与特异效应) | 0.807310 | 0.677663 | 0.936478 | 0.689393 |
| [LatentAdditive](methods/Base.md) | 0.805282 | 0.674481 | 0.933607 | 0.697420 |
| 可见单靶训练均值 | 0.811095 | 0.669247 | 0.937983 | 0.643931 |
| 双靶减搭档 | 0.548352 | 0.306101 | 0.574714 | −0.245515 |
| 三靶校正 | 0.509715 | −0.338096 | 0.531059 | −0.021179 |
| 训练条件平均效应 | 0.447598 | −1.139946 | 0.637623 | −2.297972 |
| 三靶减双靶 | 0.436118 | 0.003516 | 0.550160 | −2.024906 |
| 零效应 | — | −0.062139 | — | −9.283848 |


</details>

[四项评分和基线公式](results/formulas.md) · [九项方案汇总](methods/cts/summary.csv) · [逐次评分](methods/cts/scores.csv)

第一阶段存档　[四项方案与基线](results/scores-summary.csv) · [每组三靶平均](results/scores-per-triplet.csv) · [逐靶点均分](results/scores-per-target.csv) · [逐种子分数](results/main.csv)

### 第一阶段三种改法各提高了多少

| 方案减原版 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 提高的方向 | 均分提高的种子 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Tune001](methods/Tune001.md) | +0.016174 | +0.029380 | +0.005567 | +0.005480 | 45/48 | 6/6 |
| [SumABC](methods/SumABC.md) | +0.011410 | +0.028418 | +0.005942 | +0.002790 | 41/48 | 6/6 |
| [CellFMPT](methods/CellFMPT.md) | +0.003315 | +0.012912 | +0.007867 | +0.007456 | 42/48 | 6/6 |

**如何理解差值**　表中是 ATE-Pearson 的绝对变化。六个种子共用相同划分，部分组还共用细胞。[旧版单种子与本版六种子对照](VERIFICATION.md)列出了原版的对应分数及硬件差异。六个种子不能当作六次独立生物实验。零测与全测使用的测试细胞不同，只在相同数据集和测量设置内比较方法。

**如何理解排名**　第一阶段另有预测集成方案。纳入集成后，[192 个完整配置](results/exploration/README.md)中最高分为 [Pool11100](methods/catalog/Pool11100.md) 的 0.703342，较原版提高 0.015222，较三份原版预测集成的均分高 0.002373。多次比较复用了同一批测试结果，排名具有探索性。另有 [42 个补充配置](results/exploration/supplement.md)单独报告。

### 第二阶段 P、R、S 消融 · 平均 ATE-Pearson

在同一冻结原版上，P 保留配对差分，R 学习差分可靠性，S 将共享偏移与靶点特异修正分开。每种组合都重新拟合开启的分支。下表与历史主表使用相同的 48 折和 6 个种子，原版只作参照。

| 配置 | 90063 零测 | 90063 全测 | 211862 零测 | 211862 全测 | 四项均分 | 相对原版 | 改善数 | 改动依据 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **S** | **0.683290** | **0.645202** | **0.644510** | **0.807310** | **0.695078** | **+0.006957** | **37/48** | 🟧 间接 |
| RS | 0.682984 | 0.645288 | 0.643289 | 0.806220 | 0.694445 | +0.006325 | 35/48 | 🟧 间接 |
| PRS | 0.682753 | 0.645300 | 0.642885 | 0.805582 | 0.694130 | +0.006009 | 32/48 | 🟧 间接 |
| PS | 0.682819 | 0.645144 | 0.642597 | 0.805665 | 0.694056 | +0.005936 | 31/48 | 🟧 间接 |
| Base | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | 参照 | — | 🟦 11 |
| PR | 0.674707 | 0.625212 | 0.647405 | 0.804812 | 0.688034 | −0.000087 | 13/48 | 🟧 间接 |
| R | 0.674873 | 0.625257 | 0.646875 | 0.805003 | 0.688002 | −0.000118 | 14/48 | 🟧 间接 |
| P | 0.674742 | 0.625197 | 0.647213 | 0.804850 | 0.688000 | −0.000120 | 12/48 | 项目设计 |

**在 P、R、S 这七种配置中，单加 S 表现最好。** 它在 48 个方向与设置中有 37 个改善，但 GSE211862 零测下降 0.002538。三支合用低于单加 S，P、R 单加也没有平均收益。历史三项重点改动与本轮分别列示，避免把早期配置中的同名字母混为一谈。

[模块出处与设计](methods/prs/README.md) · [四种组合的验证问题](methods/prs/README.md#七种配置怎样训练) · [四项指标](methods/prs/README.md#分设置的完整指标) · [训练实现节选](methods/prs/implementation.md) · [分数复算](methods/prs/check.py)

<a id="previous-31"></a>

## 上周 31 种方法完整评分表

**上周有 9 篇论文为周末的改进提供了模块思路，另有 1 篇提供公共主干。** 🟦 后的数字沿用上周论文编号。点击方法名可查看上周的结果与训练记录，点击“周末用途”可查看对应改动和实验结果。用途栏留空表示现有记录未将该方法列为直接来源。

- **表格模型**　01 ReMasker、02 PMAE、03 TabINR、07 RealMLP、08 TabR 分别启发了掩码预训练、条件特征混合、残差校正、表达特征缩放和近邻检索。
- **图网络与集合模型**　04 Polynormer、05 CHAT-GNN、06 TaylorNet 分别提供全图与局部注意力、通道加权和多阶图滤波思路。18 Set Transformer 启发了集合注意力。
- **公共主干**　11 PerturBench LatentAdditive 是各项改动的起点。上述思路分别进入不同的对照或消融实验。[CellFMPT ＋ Tune001](methods/cts/README.md) 使用分空间校准和群体效应微调，未使用上述九项模块。

**两张表怎样对照**　下表保留上周的历史成绩，按 GSE90063 零测 ATE-Pearson 降序排列，末尾列出六条基线。以 GSE90063 零测的 ATE-Pearson 为例，上周 LatentAdditive 用种子 1905，分数为 **0.6797**。本页顶部的原版取六个种子均值，分数为 **0.6750**。只取本轮[种子 1905 的原版成绩](results/exploration/by-seed.csv)核对，四种设置下的全部指标均与上周一致。改进幅度按[本轮相同种子和划分的结果](#评分总表)计算。

[周末模块与论文对照](methods/origins.md#上周哪些论文进入了这次改进) · [上周原表](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a#完整评分表) · [原始精度 CSV](results/previous-31/scores-summary.csv) · [上周逐靶数据](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/scores-per-target.csv) · [评分与基线公式](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/formulas.md)

<table>
<thead>
<tr><th rowspan="2" scope="col">方法或基线</th><th rowspan="2" scope="col">周末用途</th><th colspan="4" scope="colgroup">GSE90063 零测</th><th colspan="4" scope="colgroup">GSE90063 全测</th><th colspan="4" scope="colgroup">GSE211862 零测</th><th colspan="4" scope="colgroup">GSE211862 全测</th></tr>
<tr><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th></tr>
</thead>
<tbody>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md">ReMasker</a></th><td align="left">🟦 01<br><a href="methods/catalog/early-Mask.md">掩码去噪预训练</a></td><td align="right">0.7284</td><td align="right">0.3150</td><td align="right">0.9249</td><td align="right">0.7353</td><td align="right">0.6340</td><td align="right">0.3190</td><td align="right">0.8810</td><td align="right">0.5919</td><td align="right">0.3557</td><td align="right">-2.8458</td><td align="right">0.6556</td><td align="right">-1.7213</td><td align="right">0.5289</td><td align="right">-0.9562</td><td align="right">0.6280</td><td align="right">-2.4700</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md">PMAE</a></th><td align="left">🟦 02<br><a href="methods/catalog/early-PMAE.md">条件掩码与特征混合</a></td><td align="right">0.7273</td><td align="right">0.3654</td><td align="right">0.9254</td><td align="right">0.7426</td><td align="right">0.6347</td><td align="right">0.3296</td><td align="right">0.8815</td><td align="right">0.5961</td><td align="right">0.5509</td><td align="right">-1.7741</td><td align="right">0.7517</td><td align="right">-0.7462</td><td align="right">0.6231</td><td align="right">-0.2272</td><td align="right">0.7482</td><td align="right">0.2302</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md">TabINR</a></th><td align="left">🟦 03<br><a href="methods/catalog/INR.md">坐标残差校正</a></td><td align="right">0.7262</td><td align="right">0.4344</td><td align="right">0.9238</td><td align="right">0.7461</td><td align="right">0.6337</td><td align="right">0.3351</td><td align="right">0.8803</td><td align="right">0.5908</td><td align="right">0.4353</td><td align="right">-2.5441</td><td align="right">0.6599</td><td align="right">-1.2201</td><td align="right">0.5043</td><td align="right">-1.1670</td><td align="right">0.6124</td><td align="right">-1.7932</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md">Polynormer</a></th><td align="left">🟦 04<br><a href="methods/catalog/early-Polynormer.md">局部与全图注意力</a></td><td align="right">0.7140</td><td align="right">0.4559</td><td align="right">0.9207</td><td align="right">0.7348</td><td align="right">0.6286</td><td align="right">0.3252</td><td align="right">0.8734</td><td align="right">0.5734</td><td align="right">0.6318</td><td align="right">-0.9335</td><td align="right">0.7873</td><td align="right">-0.1868</td><td align="right">0.6538</td><td align="right">0.4349</td><td align="right">0.7607</td><td align="right">0.4797</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md">CHAT-GNN</a></th><td align="left">🟦 05<br><a href="methods/catalog/CHAT-GNN.md">条件图通道注意力</a></td><td align="right">0.7128</td><td align="right">0.4565</td><td align="right">0.9169</td><td align="right">0.7154</td><td align="right">0.6261</td><td align="right">0.3164</td><td align="right">0.8656</td><td align="right">0.5727</td><td align="right">0.6342</td><td align="right">-0.4320</td><td align="right">0.8004</td><td align="right">-0.0505</td><td align="right">0.6384</td><td align="right">0.4127</td><td align="right">0.7102</td><td align="right">0.3992</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md">TaylorNet</a></th><td align="left">🟦 06<br><a href="methods/catalog/early-TaylorNet.md">多阶图滤波</a></td><td align="right">0.7103</td><td align="right">0.4286</td><td align="right">0.9163</td><td align="right">0.7273</td><td align="right">0.6226</td><td align="right">0.3225</td><td align="right">0.8670</td><td align="right">0.5852</td><td align="right">0.5954</td><td align="right">-0.7626</td><td align="right">0.7783</td><td align="right">-0.2241</td><td align="right">0.5978</td><td align="right">0.2485</td><td align="right">0.7418</td><td align="right">0.1109</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md">RealMLP</a></th><td align="left">🟦 07<br><a href="methods/catalog/early-Scale.md">基因特征缩放</a></td><td align="right">0.7080</td><td align="right">0.2448</td><td align="right">0.9258</td><td align="right">0.7069</td><td align="right">0.6268</td><td align="right">0.3211</td><td align="right">0.8941</td><td align="right">0.6110</td><td align="right">0.6000</td><td align="right">-2.1160</td><td align="right">0.7811</td><td align="right">-0.9963</td><td align="right">0.7472</td><td align="right">0.6150</td><td align="right">0.8691</td><td align="right">0.5847</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md">TabR</a></th><td align="left">🟦 08<br><a href="methods/catalog/early-Retrieval.md">近邻检索</a></td><td align="right">0.7059</td><td align="right">0.3213</td><td align="right">0.9300</td><td align="right">0.7239</td><td align="right">0.6259</td><td align="right">0.3328</td><td align="right">0.8970</td><td align="right">0.6015</td><td align="right">0.4739</td><td align="right">-2.5729</td><td align="right">0.6581</td><td align="right">-1.5024</td><td align="right">0.7384</td><td align="right">0.6002</td><td align="right">0.8717</td><td align="right">0.4991</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xLSTM-mLSTM.md">xLSTM（mLSTM）</a></th><td align="left"></td><td align="right">0.7058</td><td align="right">0.4507</td><td align="right">0.9238</td><td align="right">0.7149</td><td align="right">0.6211</td><td align="right">0.3354</td><td align="right">0.8816</td><td align="right">0.5316</td><td align="right">0.5830</td><td align="right">-1.1293</td><td align="right">0.7824</td><td align="right">-0.4770</td><td align="right">0.6409</td><td align="right">0.4072</td><td align="right">0.7598</td><td align="right">0.3394</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/GRANDE.md">GRANDE</a></th><td align="left"></td><td align="right">0.7012</td><td align="right">0.4113</td><td align="right">0.9376</td><td align="right">0.7055</td><td align="right">0.6201</td><td align="right">0.3239</td><td align="right">0.9033</td><td align="right">0.5116</td><td align="right">0.5431</td><td align="right">-1.5263</td><td align="right">0.7234</td><td align="right">-1.0642</td><td align="right">0.6369</td><td align="right">0.4947</td><td align="right">0.6316</td><td align="right">-0.3740</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md">PerturBench LatentAdditive</a></th><td align="left">🟦 11<br><a href="methods/catalog/Base.md">公共主干</a></td><td align="right">0.6797</td><td align="right">0.2040</td><td align="right">0.9172</td><td align="right">0.7366</td><td align="right">0.6270</td><td align="right">0.3723</td><td align="right">0.8985</td><td align="right">0.6453</td><td align="right">0.6381</td><td align="right">0.3361</td><td align="right">0.7982</td><td align="right">0.3396</td><td align="right">0.8064</td><td align="right">0.6745</td><td align="right">0.9344</td><td align="right">0.7132</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scLAMBDA.md">scLAMBDA</a></th><td align="left"></td><td align="right">0.6677</td><td align="right">0.2694</td><td align="right">0.9057</td><td align="right">0.7084</td><td align="right">0.6408</td><td align="right">0.3768</td><td align="right">0.8896</td><td align="right">0.6575</td><td align="right">0.6345</td><td align="right">0.0256</td><td align="right">0.8062</td><td align="right">0.0957</td><td align="right">0.8003</td><td align="right">0.6439</td><td align="right">0.9046</td><td align="right">0.1330</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpistasisEB.md">EpistasisEB</a></th><td align="left"></td><td align="right">0.6299</td><td align="right">0.0687</td><td align="right">0.9050</td><td align="right">0.7129</td><td align="right">0.5838</td><td align="right">0.2060</td><td align="right">0.8402</td><td align="right">0.6282</td><td align="right">0.5606</td><td align="right">-0.4483</td><td align="right">0.7259</td><td align="right">-0.3385</td><td align="right">0.8125</td><td align="right">0.6834</td><td align="right">0.9387</td><td align="right">0.6596</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpiK.md">EpiK</a></th><td align="left"></td><td align="right">0.6217</td><td align="right">-0.1349</td><td align="right">0.8966</td><td align="right">0.6707</td><td align="right">0.6386</td><td align="right">0.3797</td><td align="right">0.8769</td><td align="right">0.6635</td><td align="right">0.6286</td><td align="right">0.4066</td><td align="right">0.8317</td><td align="right">0.3883</td><td align="right">0.8143</td><td align="right">0.6864</td><td align="right">0.9389</td><td align="right">0.6607</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/BITS.md">BITS</a></th><td align="left"></td><td align="right">0.6020</td><td align="right">0.2174</td><td align="right">0.8866</td><td align="right">0.7154</td><td align="right">0.6563</td><td align="right">0.4099</td><td align="right">0.8921</td><td align="right">0.6482</td><td align="right">0.6069</td><td align="right">0.2759</td><td align="right">0.7376</td><td align="right">0.4287</td><td align="right">0.8026</td><td align="right">0.6681</td><td align="right">0.9370</td><td align="right">0.7387</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CRADLE-VAE.md">CRADLE-VAE</a></th><td align="left"></td><td align="right">0.5589</td><td align="right">0.0433</td><td align="right">0.8494</td><td align="right">0.6074</td><td align="right">0.5273</td><td align="right">0.2010</td><td align="right">0.8617</td><td align="right">0.4841</td><td align="right">0.5850</td><td align="right">-0.4197</td><td align="right">0.8032</td><td align="right">0.0364</td><td align="right">0.7389</td><td align="right">0.4735</td><td align="right">0.9039</td><td align="right">0.6108</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/JanossyPooling.md">Janossy Pooling</a></th><td align="left"></td><td align="right">0.5564</td><td align="right">0.0361</td><td align="right">0.9033</td><td align="right">0.6244</td><td align="right">0.6046</td><td align="right">0.3262</td><td align="right">0.8584</td><td align="right">0.4618</td><td align="right">0.6351</td><td align="right">-0.5057</td><td align="right">0.8168</td><td align="right">0.2184</td><td align="right">0.8091</td><td align="right">0.6683</td><td align="right">0.9359</td><td align="right">0.6512</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md">Set Transformer</a></th><td align="left">🟦 18<br><a href="methods/catalog/early-GateSet.md">集合自注意力</a></td><td align="right">0.5077</td><td align="right">-2.2051</td><td align="right">0.8534</td><td align="right">0.4409</td><td align="right">0.6031</td><td align="right">0.3223</td><td align="right">0.8527</td><td align="right">0.5332</td><td align="right">0.6185</td><td align="right">-1.1348</td><td align="right">0.8230</td><td align="right">-0.0952</td><td align="right">0.8086</td><td align="right">0.6675</td><td align="right">0.9329</td><td align="right">0.6375</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Scouter.md">Scouter</a></th><td align="left"></td><td align="right">0.4369</td><td align="right">-1.2249</td><td align="right">0.8387</td><td align="right">0.5574</td><td align="right">0.5365</td><td align="right">0.1332</td><td align="right">0.8600</td><td align="right">0.6169</td><td align="right">0.4977</td><td align="right">-7.0001</td><td align="right">0.8028</td><td align="right">-0.1875</td><td align="right">0.5784</td><td align="right">-2.2855</td><td align="right">0.8076</td><td align="right">0.2213</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SAMS-VAE.md">SAMS-VAE</a></th><td align="left"></td><td align="right">0.2928</td><td align="right">-0.0348</td><td align="right">0.3886</td><td align="right">-0.1419</td><td align="right">0.3480</td><td align="right">0.0356</td><td align="right">0.5881</td><td align="right">-0.2586</td><td align="right">0.5588</td><td align="right">0.1673</td><td align="right">0.7499</td><td align="right">0.0281</td><td align="right">0.6244</td><td align="right">0.3061</td><td align="right">0.7463</td><td align="right">-2.7096</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scDisInFact.md">scDisInFact</a></th><td align="left"></td><td align="right">0.2491</td><td align="right">-0.9121</td><td align="right">0.6956</td><td align="right">0.3451</td><td align="right">0.3060</td><td align="right">-0.0556</td><td align="right">0.5483</td><td align="right">0.0364</td><td align="right">0.5596</td><td align="right">0.1635</td><td align="right">0.7828</td><td align="right">-0.2569</td><td align="right">0.6693</td><td align="right">0.2536</td><td align="right">0.7857</td><td align="right">-5.0088</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xRFM.md">xRFM</a></th><td align="left"></td><td align="right">0.2082</td><td align="right">-0.2164</td><td align="right">0.5404</td><td align="right">0.0987</td><td align="right">0.4193</td><td align="right">0.1456</td><td align="right">0.8135</td><td align="right">0.2707</td><td align="right">0.5498</td><td align="right">0.0713</td><td align="right">0.6642</td><td align="right">0.2452</td><td align="right">0.6914</td><td align="right">0.5383</td><td align="right">0.8437</td><td align="right">0.5095</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Mamba-2.md">Mamba-2</a></th><td align="left"></td><td align="right">0.1746</td><td align="right">-128.4008</td><td align="right">0.6524</td><td align="right">-8.0135</td><td align="right">0.4468</td><td align="right">0.1703</td><td align="right">0.6698</td><td align="right">0.1434</td><td align="right">0.2571</td><td align="right">-36.0356</td><td align="right">0.6294</td><td align="right">-2.6269</td><td align="right">0.7306</td><td align="right">0.5888</td><td align="right">0.9069</td><td align="right">0.5981</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabPFNv2.md">TabPFNv2</a></th><td align="left"></td><td align="right">0.1736</td><td align="right">-0.1894</td><td align="right">0.0365</td><td align="right">-0.0948</td><td align="right">0.1670</td><td align="right">-0.1041</td><td align="right">0.2645</td><td align="right">-0.2884</td><td align="right">0.5127</td><td align="right">-0.1755</td><td align="right">0.6093</td><td align="right">-0.6174</td><td align="right">0.5636</td><td align="right">0.3692</td><td align="right">0.4692</td><td align="right">-3.9128</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/NAM.md">NAM</a></th><td align="left"></td><td align="right">0.1606</td><td align="right">-0.8795</td><td align="right">0.5376</td><td align="right">0.1515</td><td align="right">0.2324</td><td align="right">-0.2792</td><td align="right">0.4399</td><td align="right">0.0287</td><td align="right">0.5819</td><td align="right">0.2966</td><td align="right">0.7768</td><td align="right">0.3259</td><td align="right">0.6696</td><td align="right">0.4941</td><td align="right">0.8550</td><td align="right">0.0876</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ModernNCA.md">ModernNCA</a></th><td align="left"></td><td align="right">0.1476</td><td align="right">-42.9448</td><td align="right">0.6032</td><td align="right">-4.1868</td><td align="right">0.4240</td><td align="right">0.1362</td><td align="right">0.7081</td><td align="right">0.1529</td><td align="right">0.4971</td><td align="right">-7.2114</td><td align="right">0.7419</td><td align="right">-0.5206</td><td align="right">0.6717</td><td align="right">0.5150</td><td align="right">0.8738</td><td align="right">0.5279</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/KAN.md">KAN</a></th><td align="left"></td><td align="right">0.1450</td><td align="right">-17.9765</td><td align="right">0.6127</td><td align="right">-1.0468</td><td align="right">0.4777</td><td align="right">0.1975</td><td align="right">0.7318</td><td align="right">0.3517</td><td align="right">0.4931</td><td align="right">-5.4249</td><td align="right">0.6905</td><td align="right">-0.2496</td><td align="right">0.7138</td><td align="right">0.5675</td><td align="right">0.8851</td><td align="right">0.5156</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CellCap.md">CellCap</a></th><td align="left"></td><td align="right">0.0797</td><td align="right">-0.0284</td><td align="right">0.3464</td><td align="right">-0.1715</td><td align="right">0.0746</td><td align="right">-0.0444</td><td align="right">0.1844</td><td align="right">-0.4196</td><td align="right">0.5744</td><td align="right">0.2352</td><td align="right">0.7476</td><td align="right">-0.1177</td><td align="right">0.6807</td><td align="right">0.4270</td><td align="right">0.7582</td><td align="right">-1.9683</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/MapPFN.md">MapPFN</a></th><td align="left"></td><td align="right">0.0492</td><td align="right">-123.6244</td><td align="right">0.4387</td><td align="right">-12.3635</td><td align="right">0.0306</td><td align="right">-117.8381</td><td align="right">0.3192</td><td align="right">-14.9808</td><td align="right">0.1617</td><td align="right">-28.7446</td><td align="right">0.5606</td><td align="right">-4.0547</td><td align="right">0.1434</td><td align="right">-28.9386</td><td align="right">0.4219</td><td align="right">-5.9182</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabM.md">TabM</a></th><td align="left"></td><td align="right">0.0432</td><td align="right">-45.2689</td><td align="right">0.2714</td><td align="right">-3.2833</td><td align="right">0.4390</td><td align="right">0.1553</td><td align="right">0.7303</td><td align="right">0.1321</td><td align="right">0.5166</td><td align="right">-0.8138</td><td align="right">0.7472</td><td align="right">0.1691</td><td align="right">0.6838</td><td align="right">0.5430</td><td align="right">0.8308</td><td align="right">0.4939</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PerturbedVAE.md">PerturbedVAE</a></th><td align="left"></td><td align="right">0.0078</td><td align="right">-0.1274</td><td align="right">-0.0191</td><td align="right">-0.2673</td><td align="right">0.0152</td><td align="right">-0.0745</td><td align="right">0.0760</td><td align="right">-0.4844</td><td align="right">0.1124</td><td align="right">-0.0924</td><td align="right">0.2156</td><td align="right">-0.8918</td><td align="right">0.1941</td><td align="right">-0.0241</td><td align="right">0.2076</td><td align="right">-8.5238</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 训练条件平均效应</th><td align="left">评分参照</td><td align="right">0.6321</td><td align="right">-0.1401</td><td align="right">0.9048</td><td align="right">0.6623</td><td align="right">0.5852</td><td align="right">0.1193</td><td align="right">0.8441</td><td align="right">0.6585</td><td align="right">0.4065</td><td align="right">-2.6407</td><td align="right">0.6371</td><td align="right">-1.4034</td><td align="right">0.4476</td><td align="right">-1.1399</td><td align="right">0.6376</td><td align="right">-2.2980</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 可见单靶训练均值</th><td align="left">评分参照</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.6212</td><td align="right">0.3503</td><td align="right">0.8697</td><td align="right">0.6512</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.8111</td><td align="right">0.6692</td><td align="right">0.9380</td><td align="right">0.6439</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 双靶减搭档</th><td align="left">评分参照</td><td align="right">0.1762</td><td align="right">-1.0458</td><td align="right">0.6445</td><td align="right">0.3763</td><td align="right">0.1633</td><td align="right">-0.6526</td><td align="right">0.4366</td><td align="right">0.1004</td><td align="right">0.5584</td><td align="right">0.2261</td><td align="right">0.6622</td><td align="right">0.3186</td><td align="right">0.5484</td><td align="right">0.3061</td><td align="right">0.5747</td><td align="right">-0.2455</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶减搭档双靶</th><td align="left">评分参照</td><td align="right">-0.0395</td><td align="right">-8.6062</td><td align="right">-0.2244</td><td align="right">-2.9449</td><td align="right">-0.0260</td><td align="right">-5.3368</td><td align="right">-0.1982</td><td align="right">-2.3506</td><td align="right">0.4447</td><td align="right">-0.1307</td><td align="right">0.6120</td><td align="right">0.0130</td><td align="right">0.4361</td><td align="right">0.0035</td><td align="right">0.5502</td><td align="right">-2.0249</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶校正</th><td align="left">评分参照</td><td align="right">0.1365</td><td align="right">-13.1083</td><td align="right">0.5681</td><td align="right">-2.3015</td><td align="right">0.1199</td><td align="right">-8.1158</td><td align="right">0.4672</td><td align="right">-1.4326</td><td align="right">0.5183</td><td align="right">-0.6904</td><td align="right">0.6248</td><td align="right">0.2163</td><td align="right">0.5097</td><td align="right">-0.3381</td><td align="right">0.5311</td><td align="right">-0.0212</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 零效应</th><td align="left">评分参照</td><td align="right">—</td><td align="right">-0.0377</td><td align="right">—</td><td align="right">-0.2273</td><td align="right">—</td><td align="right">-0.0601</td><td align="right">—</td><td align="right">-0.4831</td><td align="right">—</td><td align="right">-0.1339</td><td align="right">—</td><td align="right">-0.9483</td><td align="right">—</td><td align="right">-0.0621</td><td align="right">—</td><td align="right">-9.2838</td></tr>
</tbody>
</table>

每个设置先对每组的三个靶点等权平均，再对四组等权平均。表格可横向滚动查看全部 16 列指标。数值栏的「—」表示零效应基线的 Pearson 无定义，空白表示零测时无法计算可见单靶训练均值。

[返回本轮评分总表](#评分总表) · [查看各模块的改动与来源](methods/origins.md)

## 实测与预测 · 训练和验证曲线

**组合实验**　[各阶段训练与验证曲线](methods/cts/curves.md) · [六页曲线 PDF](methods/cts/training_curves.pdf) · [训练日志](methods/cts/loss_traces.csv) · [验证选点](methods/cts/checkpoints.csv)

### 第一阶段四项方案

每幅图按行轮换三个还原目标，按列比较原版与三种改法。横轴为实测效应，纵轴为预测效应，虚线表示两者相等。每个面板叠加六个种子的预测，图上分数取六个独立算出的分数的平均值。

| 设置 | 逐靶结果 | 预测与训练曲线 | 第 1 组 | 第 2 组 | 第 3 组 | 第 4 组 |
| --- | --- | --- | --- | --- | --- | --- |
| [GSE90063 · 零测](gallery/GSE90063-zero.md) | [分数](results/GSE90063-zero.md) | [12 个方向](learning-curves/GSE90063-zero.md) | [查看大图](gallery/plots/GSE90063-zero-p1.png) | [查看大图](gallery/plots/GSE90063-zero-p2.png) | [查看大图](gallery/plots/GSE90063-zero-p3.png) | [查看大图](gallery/plots/GSE90063-zero-p4.png) |
| [GSE90063 · 全测](gallery/GSE90063-full.md) | [分数](results/GSE90063-full.md) | [12 个方向](learning-curves/GSE90063-full.md) | [查看大图](gallery/plots/GSE90063-full-p1.png) | [查看大图](gallery/plots/GSE90063-full-p2.png) | [查看大图](gallery/plots/GSE90063-full-p3.png) | [查看大图](gallery/plots/GSE90063-full-p4.png) |
| [GSE211862 · 零测](gallery/GSE211862-zero.md) | [分数](results/GSE211862-zero.md) | [12 个方向](learning-curves/GSE211862-zero.md) | [查看大图](gallery/plots/GSE211862-zero-p1.png) | [查看大图](gallery/plots/GSE211862-zero-p2.png) | [查看大图](gallery/plots/GSE211862-zero-p3.png) | [查看大图](gallery/plots/GSE211862-zero-p4.png) |
| [GSE211862 · 全测](gallery/GSE211862-full.md) | [分数](results/GSE211862-full.md) | [12 个方向](learning-curves/GSE211862-full.md) | [查看大图](gallery/plots/GSE211862-full-p1.png) | [查看大图](gallery/plots/GSE211862-full-p2.png) | [查看大图](gallery/plots/GSE211862-full-p3.png) | [查看大图](gallery/plots/GSE211862-full-p4.png) |

<table>
<tr><td width="50%"><strong>GSE90063 · 零测 · 第 1 组</strong><br><a href="gallery/plots/GSE90063-zero-p1.png"><img src="gallery/plots/GSE90063-zero-p1.png" alt="GSE90063 · 零测 第 1 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE90063 · 全测 · 第 1 组</strong><br><a href="gallery/plots/GSE90063-full-p1.png"><img src="gallery/plots/GSE90063-full-p1.png" alt="GSE90063 · 全测 第 1 组实测与预测" width="100%"></a></td></tr>
<tr><td width="50%"><strong>GSE211862 · 零测 · 第 1 组</strong><br><a href="gallery/plots/GSE211862-zero-p1.png"><img src="gallery/plots/GSE211862-zero-p1.png" alt="GSE211862 · 零测 第 1 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE211862 · 全测 · 第 1 组</strong><br><a href="gallery/plots/GSE211862-full-p1.png"><img src="gallery/plots/GSE211862-full-p1.png" alt="GSE211862 · 全测 第 1 组实测与预测" width="100%"></a></td></tr>
</table>

<details>
<summary>第 2 组 · 展开四种设置的预测图</summary>

<table>
<tr><td width="50%"><strong>GSE90063 · 零测 · 第 2 组</strong><br><a href="gallery/plots/GSE90063-zero-p2.png"><img src="gallery/plots/GSE90063-zero-p2.png" alt="GSE90063 · 零测 第 2 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE90063 · 全测 · 第 2 组</strong><br><a href="gallery/plots/GSE90063-full-p2.png"><img src="gallery/plots/GSE90063-full-p2.png" alt="GSE90063 · 全测 第 2 组实测与预测" width="100%"></a></td></tr>
<tr><td width="50%"><strong>GSE211862 · 零测 · 第 2 组</strong><br><a href="gallery/plots/GSE211862-zero-p2.png"><img src="gallery/plots/GSE211862-zero-p2.png" alt="GSE211862 · 零测 第 2 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE211862 · 全测 · 第 2 组</strong><br><a href="gallery/plots/GSE211862-full-p2.png"><img src="gallery/plots/GSE211862-full-p2.png" alt="GSE211862 · 全测 第 2 组实测与预测" width="100%"></a></td></tr>
</table>

</details>

<details>
<summary>第 3 组 · 展开四种设置的预测图</summary>

<table>
<tr><td width="50%"><strong>GSE90063 · 零测 · 第 3 组</strong><br><a href="gallery/plots/GSE90063-zero-p3.png"><img src="gallery/plots/GSE90063-zero-p3.png" alt="GSE90063 · 零测 第 3 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE90063 · 全测 · 第 3 组</strong><br><a href="gallery/plots/GSE90063-full-p3.png"><img src="gallery/plots/GSE90063-full-p3.png" alt="GSE90063 · 全测 第 3 组实测与预测" width="100%"></a></td></tr>
<tr><td width="50%"><strong>GSE211862 · 零测 · 第 3 组</strong><br><a href="gallery/plots/GSE211862-zero-p3.png"><img src="gallery/plots/GSE211862-zero-p3.png" alt="GSE211862 · 零测 第 3 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE211862 · 全测 · 第 3 组</strong><br><a href="gallery/plots/GSE211862-full-p3.png"><img src="gallery/plots/GSE211862-full-p3.png" alt="GSE211862 · 全测 第 3 组实测与预测" width="100%"></a></td></tr>
</table>

</details>

<details>
<summary>第 4 组 · 展开四种设置的预测图</summary>

<table>
<tr><td width="50%"><strong>GSE90063 · 零测 · 第 4 组</strong><br><a href="gallery/plots/GSE90063-zero-p4.png"><img src="gallery/plots/GSE90063-zero-p4.png" alt="GSE90063 · 零测 第 4 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE90063 · 全测 · 第 4 组</strong><br><a href="gallery/plots/GSE90063-full-p4.png"><img src="gallery/plots/GSE90063-full-p4.png" alt="GSE90063 · 全测 第 4 组实测与预测" width="100%"></a></td></tr>
<tr><td width="50%"><strong>GSE211862 · 零测 · 第 4 组</strong><br><a href="gallery/plots/GSE211862-zero-p4.png"><img src="gallery/plots/GSE211862-zero-p4.png" alt="GSE211862 · 零测 第 4 组实测与预测" width="100%"></a></td><td width="50%"><strong>GSE211862 · 全测 · 第 4 组</strong><br><a href="gallery/plots/GSE211862-full-p4.png"><img src="gallery/plots/GSE211862-full-p4.png" alt="GSE211862 · 全测 第 4 组实测与预测" width="100%"></a></td></tr>
</table>

</details>

[16 张预测拼图](gallery/README.md) · [48 张逐靶训练图](learning-curves/README.md) · [验证选点](learning-curves/checkpoints.csv) · [逐步记录](learning-curves/traces.csv)

**训练记录**　288 次群体均值微调中，83 次在验证集上选中了更新前的权重。残差分支有 18 次选中第 0 步。CellFMPT 复用原版主干，通过验证数据估计权重，没有独立的神经网络损失曲线。验证集早停本身不能证明收敛。

## 任务、数据与复算

以恢复 A 为例，训练可以看到对照、B、C、AB、AC、BC、ABC。目标是估计 A 单独作用时相对同批训练对照的平均表达变化。A 在组合中出现过。

| 设置 | A 单靶的使用方式 | GSE90063 第 1 组 Stat3 |
| --- | --- | --- |
| 零测 | A 单靶训练与验证均隐藏。仅用冻结的约 30% 评分，其余单靶闲置 | 355 个测试细胞 |
| 全测 | 各条件按约 70% / 15% / 15% 分训练、验证、测试，A 也参与 | 176 个测试细胞 |

[数据标签、细胞数及划分](protocol/README.md) · [48 个方向的划分指纹](protocol/folds.csv) · [消融对照](results/ablations.md) · [验证范围](VERIFICATION.md) · [从原始数据重训原版单折](training/README.md)

在本仓库根目录运行以下命令即可离线复算存档分数，安装依赖时可能需要联网。

```bash
python -m pip install -r requirements.txt
python verify.py
python -B methods/cts/check.py
python learning-curves/redraw.py --check
```

第一阶段四个方案和简单基线提供逐基因效应向量。其他完整配置可从逐方向记录重新汇总。原始单细胞矩阵、检查点与覆盖全部配置的端到端训练流程未打包。

## 方法与论文总表

[上周完整评分表](#previous-31) · [**按上周编号查论文、使用位置和实验结果**](methods/origins.md) · [192 项六种子排名](results/exploration/README.md) · [42 项补充实验](results/exploration/supplement.md)

- 🟦 **上周沿用**　表格方法包括 01 ReMasker、02 PMAE、03 TabINR、07 RealMLP、08 TabR。图网络包括 04 Polynormer、05 CHAT-GNN、06 TaylorNet。另有 11 LatentAdditive 主干和 18 Set Transformer。
- 🟧 **本轮新增依据**　例如 OCCAM、非负堆叠回归、PCA 综述、LoRA 和 REINFORCE。颜色标明参考来源，不代表论文的发表时间或首创性。
- 🟦 🟧 **混合使用**　[Effect_INR](methods/catalog/Effect_INR.md) 同时借鉴 03 TabINR 和 OCCAM。没有单独外部依据的改动标为“项目设计”。

**单种子初筛**　🟧 [Policy 单步强化学习](methods/catalog/early-Policy.md) 和 🟦 [Mask 掩码预训练](methods/catalog/early-Mask.md) 均有实测记录。两项都未用于 CellFMPT ＋ Tune001。[比较同种子原版、监督路由与两项试验](methods/origins.md#training)

[逐类出处与设计贡献](methods/provenance.md) · [P、R、S 及四种联合配置](methods/prs/README.md)

[29 类改动与全部 234 项配置](methods/catalog/README.md) · [逐项来源与开关 CSV](methods/catalog/configurations.csv) · [逐项分数与对照 CSV](methods/catalog/scores.csv)

| 方案 | 需要解决的问题 | 实际实现 | 比较依据 | 参考来源 |
| --- | --- | --- | --- | --- |
| [LatentAdditive](methods/Base.md) | 如何从组合中估计单靶效应 | 编码对照与扰动，在潜空间相加后解码 | [PerturBench](https://arxiv.org/abs/2408.10609) 的任务适配版 | 🟦 11 |
| [Tune001](methods/Tune001.md) | 细胞重建误差与群体效应评分不完全一致 | 按条件均值微调，再用验证集学习非负组合权重 | 与仅校准的 FBMPT 相比，均分提高 0.000481 | 🟧 |
| [SumABC](methods/SumABC.md) | 对照重建、效应幅度及残差是否需要分别处理 | 在原版预测上叠加三个分支的校正量 | 与三项校正取均值的 MeanABC 相比，提高 0.005892 | 🟧 |
| [CellFMPT](methods/CellFMPT.md) | 不同表达方向的组内变异是否影响差分可靠性 | 将表达空间分为两部分，分别融合模型和经验估计 | 与统一权重的 FMPT 相比，提高 0.001525 | 🟧 |
| [S](methods/cts/README.md#shared) | 共同偏移可能混入靶点差异 | 在三个单靶预测上中心化特异分支 | 直接继承 Dual111，LoRA 提供低维映射启发 | 🟧 间接 |
| [C＋T、C＋S、T＋S、C＋T＋S](methods/cts/results.md) | 单项收益能否相加 | 按需微调、校正，最后只校准一次 | [四种组合与各自对照](methods/cts/results.md) | 🟧 按分支 |

除原版外，表中名称均为本项目配置。各方法页列出参考论文、公式、实现和局限。可继续查看[方法代码与复算样例](methods/README.md)、[第一阶段 Word 方法总表](results/method-report.docx)及[完整实验排名](results/exploration/README.md)。
