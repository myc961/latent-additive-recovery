# 完整探索记录

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../../methods/origins.md) · [强化学习与预训练](../../methods/origins.md#training)

[首页](../../README.md) · [逐项汇总](summary.csv) · [逐种子](by-seed.csv) · [消融差值](contrasts.csv) · [全部分数与增量](all-scores.csv) · [补充实验](supplement.md)

点击下表配置名可查模块、公式、论文来源、代码和配对分差。[按模块类型查找](../../methods/catalog/README.md) · [常用组合拆解](../../methods/modules.md)

主表包含原版、神经网络变体、校准方式、组合和消融，合计 192 个配置。每种配置在相同的六个种子和 48 个方向上统计。加上单种子 26 项、三种子 14 项、仅全测 2 项，共 234 个配置。部分方法直接复用已训练的主干或参数。另做的跨种子集成属于计算对照。

表内前四列给出每个协议实际的 ATE-Pearson，最后两列为四设置等权平均分和相对原版的平均变化。按平均分降序排列。首页重点介绍其中三个改进，完整排名中包含更高分的集成。Boost000 和 Boost100 在 GSE211862 全测的部分 Top20 Pearson 无定义，对应汇总保留空白。

**最高分的解释**　Pool11100 在同一种子内等权平均 CHAT-GNN_INR、Effect_INR 与 PrecisionShrink 三份预测。其平均分为 0.703342，比单份原版均分高 0.015222。取三个不同种子的原版等权集成，再平均所有 20 种取法，得到 0.700969。Pool11100 只比这个对照高 0.002373。仅匹配主干份数，计算成本仍不完全相同。

[GSE90063 · 零测 逐方向 CSV](targets/GSE90063-zero.csv) · [GSE90063 · 全测 逐方向 CSV](targets/GSE90063-full.csv) · [GSE211862 · 零测 逐方向 CSV](targets/GSE211862-zero.csv) · [GSE211862 · 全测 逐方向 CSV](targets/GSE211862-full.csv)

## 六种子配置总表

| 序 | 配置 | 类别 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项平均 | 相对原版 |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | [Pool11100](../../methods/catalog/Pool11100.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.697301 | 0.652883 | 0.652507 | 0.810679 | 0.703342 | +0.015222 |
| 2 | [Pool11110](../../methods/catalog/Pool11110.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.694915 | 0.652848 | 0.653005 | 0.811243 | 0.703003 | +0.014882 |
| 3 | [Pool11101](../../methods/catalog/Pool11101.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.695404 | 0.653050 | 0.653097 | 0.809977 | 0.702882 | +0.014761 |
| 4 | [Pool10100](../../methods/catalog/Pool10100.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.698144 | 0.653033 | 0.649933 | 0.810091 | 0.702801 | +0.014680 |
| 5 | [Pool01100](../../methods/catalog/Pool01100.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.692610 | 0.653499 | 0.652891 | 0.810968 | 0.702492 | +0.014372 |
| 6 | [Cal101](../../methods/catalog/Cal101.md) 🟦 05 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.700390 | 0.653930 | 0.644308 | 0.810557 | 0.702296 | +0.014176 |
| 7 | [Tune001](../../methods/catalog/Tune001.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.691130 | 0.654577 | 0.652615 | 0.810762 | 0.702271 | +0.014151 |
| 8 | [Pool11111](../../methods/catalog/Pool11111.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.693244 | 0.652293 | 0.653007 | 0.810493 | 0.702259 | +0.014139 |
| 9 | [Pool11010](../../methods/catalog/Pool11010.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.694161 | 0.651365 | 0.652659 | 0.810833 | 0.702254 | +0.014134 |
| 10 | [Tune101](../../methods/catalog/Tune101.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.691527 | 0.654237 | 0.652360 | 0.810739 | 0.702216 | +0.014095 |
| 11 | [Tune111](../../methods/catalog/Tune111.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.691358 | 0.654198 | 0.652434 | 0.810781 | 0.702193 | +0.014072 |
| 12 | [Tune011](../../methods/catalog/Tune011.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.690647 | 0.654411 | 0.652738 | 0.810817 | 0.702153 | +0.014033 |
| 13 | [Pool10110](../../methods/catalog/Pool10110.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.693938 | 0.652230 | 0.651484 | 0.810899 | 0.702138 | +0.014017 |
| 14 | [Obj110](../../methods/catalog/Obj110.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.692270 | 0.654170 | 0.651275 | 0.810786 | 0.702125 | +0.014005 |
| 15 | [Pool11001](../../methods/catalog/Pool11001.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.694745 | 0.651612 | 0.652821 | 0.809060 | 0.702060 | +0.013939 |
| 16 | [Pool01110](../../methods/catalog/Pool01110.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.690582 | 0.652781 | 0.652816 | 0.811545 | 0.701931 | +0.013811 |
| 17 | [Pool10101](../../methods/catalog/Pool10101.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.694690 | 0.652317 | 0.651507 | 0.809056 | 0.701893 | +0.013772 |
| 18 | [FBMPT](../../methods/catalog/FBMPT.md) 🟧 | [主干对照](../../methods/catalog/group-control.md) | 0.691748 | 0.654305 | 0.650574 | 0.810531 | 0.701790 | +0.013669 |
| 19 | [Cal011](../../methods/catalog/Cal011.md) 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.689039 | 0.654266 | 0.652744 | 0.810842 | 0.701723 | +0.013602 |
| 20 | [Cal111](../../methods/catalog/Cal111.md) 🟦 05 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.695052 | 0.653719 | 0.647159 | 0.810938 | 0.701717 | +0.013597 |
| 21 | [Pool01101](../../methods/catalog/Pool01101.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.691187 | 0.652856 | 0.652918 | 0.809850 | 0.701703 | +0.013582 |
| 22 | [Pool11011](../../methods/catalog/Pool11011.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.692624 | 0.651102 | 0.653017 | 0.810052 | 0.701699 | +0.013578 |
| 23 | [Equal](../../methods/catalog/Equal.md) 🟧 | [差分校正](../../methods/catalog/group-precision.md) | 0.692346 | 0.654301 | 0.649717 | 0.810137 | 0.701625 | +0.013505 |
| 24 | [EqualShrink](../../methods/catalog/EqualShrink.md) 🟧 | [差分校正](../../methods/catalog/group-precision.md) | 0.692036 | 0.654225 | 0.650043 | 0.810143 | 0.701612 | +0.013491 |
| 25 | [Precision](../../methods/catalog/Precision.md) 🟧 | [差分校正](../../methods/catalog/group-precision.md) | 0.692336 | 0.654350 | 0.649352 | 0.810385 | 0.701606 | +0.013485 |
| 26 | [PrecisionShrink](../../methods/catalog/PrecisionShrink.md) 🟧 | [差分校正](../../methods/catalog/group-precision.md) | 0.691960 | 0.654325 | 0.649677 | 0.810378 | 0.701585 | +0.013464 |
| 27 | [Obj111](../../methods/catalog/Obj111.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.692193 | 0.654169 | 0.650687 | 0.808581 | 0.701408 | +0.013287 |
| 28 | [Mix](../../methods/catalog/Mix.md) 🟧 | [验证集组合](../../methods/catalog/group-mix.md) | 0.689035 | 0.652109 | 0.651549 | 0.812019 | 0.701178 | +0.013057 |
| 29 | [Obj101](../../methods/catalog/Obj101.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.691622 | 0.654348 | 0.649948 | 0.808480 | 0.701099 | +0.012979 |
| 30 | [Pool10111](../../methods/catalog/Pool10111.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.691664 | 0.651095 | 0.651699 | 0.809884 | 0.701086 | +0.012965 |
| 31 | [Pool11000](../../methods/catalog/Pool11000.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.694915 | 0.649548 | 0.650329 | 0.809296 | 0.701022 | +0.012902 |
| 32 | [Pool01111](../../methods/catalog/Pool01111.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.689225 | 0.651592 | 0.652501 | 0.810474 | 0.700948 | +0.012827 |
| 33 | [Pool10010](../../methods/catalog/Pool10010.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.692842 | 0.649855 | 0.650208 | 0.810226 | 0.700782 | +0.012662 |
| 34 | [Pool01010](../../methods/catalog/Pool01010.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.687663 | 0.650663 | 0.652821 | 0.811208 | 0.700588 | +0.012468 |
| 35 | [Pool10001](../../methods/catalog/Pool10001.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.693905 | 0.649801 | 0.650303 | 0.807156 | 0.700291 | +0.012171 |
| 36 | [SumABC](../../methods/catalog/SumABC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.686366 | 0.653615 | 0.652990 | 0.808072 | 0.700261 | +0.012140 |
| 37 | [Pool01001](../../methods/catalog/Pool01001.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.688395 | 0.650582 | 0.653029 | 0.808492 | 0.700124 | +0.012004 |
| 38 | [Anchor](../../methods/catalog/Anchor.md) 🟧 | [差分校正](../../methods/catalog/group-precision.md) | 0.692498 | 0.654335 | 0.644292 | 0.809210 | 0.700084 | +0.011963 |
| 39 | [Mix_FBPT](../../methods/catalog/Mix_FBPT.md) 🟧 | [验证集组合](../../methods/catalog/group-mix.md) | 0.689035 | 0.651319 | 0.651549 | 0.808186 | 0.700022 | +0.011902 |
| 40 | [Pool10011](../../methods/catalog/Pool10011.md) 🟦 03、05 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.690512 | 0.648934 | 0.651323 | 0.809095 | 0.699966 | +0.011846 |
| 41 | [Mix_FBP](../../methods/catalog/Mix_FBP.md) 🟧 | [验证集组合](../../methods/catalog/group-mix.md) | 0.689230 | 0.651538 | 0.650620 | 0.808103 | 0.699873 | +0.011752 |
| 42 | [Pool01011](../../methods/catalog/Pool01011.md) 🟦 03 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.687203 | 0.649626 | 0.652582 | 0.809936 | 0.699837 | +0.011716 |
| 43 | [Pool00110](../../methods/catalog/Pool00110.md) 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.686740 | 0.650903 | 0.650401 | 0.811104 | 0.699787 | +0.011666 |
| 44 | [SumBC](../../methods/catalog/SumBC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.687843 | 0.653514 | 0.649591 | 0.808101 | 0.699762 | +0.011642 |
| 45 | [SumAB](../../methods/catalog/SumAB.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.685853 | 0.651922 | 0.651318 | 0.807831 | 0.699231 | +0.011111 |
| 46 | [ValChoice](../../methods/catalog/ValChoice.md) 🟧 | [验证选型](../../methods/catalog/group-select.md) | 0.692018 | 0.648632 | 0.650896 | 0.805316 | 0.699215 | +0.011095 |
| 47 | [Mix_FBT](../../methods/catalog/Mix_FBT.md) 🟧 | [验证集组合](../../methods/catalog/group-mix.md) | 0.689263 | 0.650472 | 0.649912 | 0.807136 | 0.699196 | +0.011075 |
| 48 | [Pool00101](../../methods/catalog/Pool00101.md) 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.687828 | 0.650446 | 0.650324 | 0.808177 | 0.699194 | +0.011073 |
| 49 | [LeaveBias](../../methods/catalog/LeaveBias.md) 🟧 | [内层校准](../../methods/catalog/group-inner.md) | 0.679795 | 0.652109 | 0.652382 | 0.812019 | 0.699076 | +0.010956 |
| 50 | [ScaledBias:Effect](../../methods/catalog/ScaledBias-Effect.md) 🟧 | [偏差校正](../../methods/catalog/group-bias.md) | 0.687323 | 0.650614 | 0.648909 | 0.808369 | 0.698804 | +0.010683 |
| 51 | [ScaledBias:CHAT-GNN](../../methods/catalog/ScaledBias-CHAT-GNN.md) 🟦 05 | [偏差校正](../../methods/catalog/group-bias.md) | 0.697925 | 0.650037 | 0.639998 | 0.806986 | 0.698736 | +0.010616 |
| 52 | [ScaledBias:CHAT-GNN_Effect](../../methods/catalog/ScaledBias-CHAT-GNN_Effect.md) 🟦 05 🟧 | [偏差校正](../../methods/catalog/group-bias.md) | 0.693158 | 0.649600 | 0.643177 | 0.808767 | 0.698675 | +0.010555 |
| 53 | [ScaledBias:Base](../../methods/catalog/ScaledBias-Base.md) 项目设计 | [偏差校正](../../methods/catalog/group-bias.md) | 0.689514 | 0.650606 | 0.646860 | 0.807227 | 0.698552 | +0.010431 |
| 54 | [Pool00111](../../methods/catalog/Pool00111.md) 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.685359 | 0.648847 | 0.650333 | 0.809514 | 0.698513 | +0.010393 |
| 55 | [Sub11](../../methods/catalog/Sub11.md) 🟧 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.687248 | 0.651560 | 0.646831 | 0.807679 | 0.698330 | +0.010209 |
| 56 | [Bias:Base](../../methods/catalog/Bias-Base.md) 项目设计 | [偏差校正](../../methods/catalog/group-bias.md) | 0.692551 | 0.650820 | 0.644442 | 0.804408 | 0.698055 | +0.009935 |
| 57 | [Gate0111](../../methods/catalog/Gate0111.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.693608 | 0.648608 | 0.644626 | 0.804895 | 0.697934 | +0.009814 |
| 58 | [Gate0110](../../methods/catalog/Gate0110.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.693675 | 0.648535 | 0.644700 | 0.804708 | 0.697905 | +0.009784 |
| 59 | [Tune000](../../methods/catalog/Tune000.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.681812 | 0.645329 | 0.653388 | 0.810628 | 0.697789 | +0.009669 |
| 60 | [Tune010](../../methods/catalog/Tune010.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.681140 | 0.645216 | 0.653731 | 0.810674 | 0.697690 | +0.009570 |
| 61 | [Bias:CHAT-GNN](../../methods/catalog/Bias-CHAT-GNN.md) 🟦 05 | [偏差校正](../../methods/catalog/group-bias.md) | 0.699583 | 0.650287 | 0.635992 | 0.804787 | 0.697662 | +0.009542 |
| 62 | [Bias:Effect](../../methods/catalog/Bias-Effect.md) 🟧 | [偏差校正](../../methods/catalog/group-bias.md) | 0.690294 | 0.650619 | 0.644071 | 0.805542 | 0.697632 | +0.009511 |
| 63 | [Bias:CHAT-GNN_Effect](../../methods/catalog/Bias-CHAT-GNN_Effect.md) 🟦 05 🟧 | [偏差校正](../../methods/catalog/group-bias.md) | 0.694263 | 0.649850 | 0.639395 | 0.805998 | 0.697377 | +0.009256 |
| 64 | [CHAT-GNN_Weighted_INR](../../methods/catalog/CHAT-GNN_Weighted_INR.md) 🟦 03、05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.689489 | 0.647607 | 0.643991 | 0.807961 | 0.697262 | +0.009141 |
| 65 | [InnerMix](../../methods/catalog/InnerMix.md) 🟧 | [内层校准](../../methods/catalog/group-inner.md) | 0.683378 | 0.652109 | 0.641332 | 0.812019 | 0.697210 | +0.009089 |
| 66 | [CHAT-GNN_INR](../../methods/catalog/CHAT-GNN_INR.md) 🟦 03、05 | [主干与校正](../../methods/catalog/group-core.md) | 0.693132 | 0.646978 | 0.641135 | 0.806621 | 0.696967 | +0.008846 |
| 67 | [Effect_INR](../../methods/catalog/Effect_INR.md) 🟦 03 🟧 | [主干与校正](../../methods/catalog/group-core.md) | 0.681919 | 0.647098 | 0.650018 | 0.808372 | 0.696852 | +0.008731 |
| 68 | [Gate0000](../../methods/catalog/Gate0000.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681574 | 0.648057 | 0.648093 | 0.809342 | 0.696766 | +0.008646 |
| 69 | [CHAT-GNN_Rewired_INR](../../methods/catalog/CHAT-GNN_Rewired_INR.md) 🟦 03、05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.688363 | 0.647100 | 0.645460 | 0.806118 | 0.696760 | +0.008640 |
| 70 | [Gate0001](../../methods/catalog/Gate0001.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681551 | 0.648057 | 0.648060 | 0.809342 | 0.696752 | +0.008632 |
| 71 | [CHAT-GNN_Effect_INR](../../methods/catalog/CHAT-GNN_Effect_INR.md) 🟦 03、05 🟧 | [主干与校正](../../methods/catalog/group-core.md) | 0.687101 | 0.646315 | 0.645082 | 0.808459 | 0.696739 | +0.008619 |
| 72 | [Gate0010](../../methods/catalog/Gate0010.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681946 | 0.647796 | 0.647761 | 0.809194 | 0.696674 | +0.008554 |
| 73 | [Gate0011](../../methods/catalog/Gate0011.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681963 | 0.647780 | 0.647684 | 0.809113 | 0.696635 | +0.008515 |
| 74 | [INR](../../methods/catalog/INR.md) 🟦 03 | [主干与校正](../../methods/catalog/group-core.md) | 0.684043 | 0.647200 | 0.648112 | 0.806719 | 0.696518 | +0.008398 |
| 75 | [WeightedIntercept](../../methods/catalog/WeightedIntercept.md) 项目设计 | [残差回归](../../methods/catalog/group-regression.md) | 0.680598 | 0.646153 | 0.649706 | 0.808938 | 0.696349 | +0.008228 |
| 76 | [MeanBC](../../methods/catalog/MeanBC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.682557 | 0.645055 | 0.648672 | 0.808646 | 0.696233 | +0.008112 |
| 77 | [CellFMPT](../../methods/catalog/CellFMPT.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.678271 | 0.638109 | 0.654915 | 0.812737 | 0.696008 | +0.007887 |
| 78 | [PrecisionRidge](../../methods/catalog/PrecisionRidge.md) 🟧 | [残差回归](../../methods/catalog/group-regression.md) | 0.679298 | 0.643849 | 0.649198 | 0.810493 | 0.695709 | +0.007589 |
| 79 | [Tune110](../../methods/catalog/Tune110.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.677643 | 0.640694 | 0.653274 | 0.810668 | 0.695570 | +0.007449 |
| 80 | [CellFMP](../../methods/catalog/CellFMP.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677863 | 0.639538 | 0.652748 | 0.811864 | 0.695503 | +0.007383 |
| 81 | [Tune100](../../methods/catalog/Tune100.md) 🟧 | [微调后单主干校准](../../methods/catalog/group-tune.md) | 0.677766 | 0.640568 | 0.653026 | 0.810623 | 0.695496 | +0.007375 |
| 82 | [Pool00011](../../methods/catalog/Pool00011.md) 🟧 | [预测等权集成](../../methods/catalog/group-pool.md) | 0.680606 | 0.643330 | 0.649471 | 0.808163 | 0.695392 | +0.007272 |
| 83 | [Gate0101](../../methods/catalog/Gate0101.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.693898 | 0.649427 | 0.637869 | 0.799207 | 0.695100 | +0.006980 |
| 84 | [CellFM](../../methods/catalog/CellFM.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.678138 | 0.639550 | 0.650499 | 0.811398 | 0.694896 | +0.006776 |
| 85 | [CHAT-GNN_Self_INR](../../methods/catalog/CHAT-GNN_Self_INR.md) 🟦 03、05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.686012 | 0.647445 | 0.639087 | 0.806883 | 0.694857 | +0.006736 |
| 86 | [Cal100](../../methods/catalog/Cal100.md) 🟦 05 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.686177 | 0.639594 | 0.643237 | 0.810372 | 0.694845 | +0.006725 |
| 87 | [Gate0100](../../methods/catalog/Gate0100.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.693923 | 0.649417 | 0.637336 | 0.798234 | 0.694727 | +0.006607 |
| 88 | [MeanAB](../../methods/catalog/MeanAB.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.680604 | 0.640837 | 0.649416 | 0.807618 | 0.694619 | +0.006498 |
| 89 | [Obj010](../../methods/catalog/Obj010.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.677316 | 0.639141 | 0.650914 | 0.810591 | 0.694491 | +0.006370 |
| 90 | [FMPT](../../methods/catalog/FMPT.md) 🟧 | [主干对照](../../methods/catalog/group-control.md) | 0.677607 | 0.639509 | 0.650395 | 0.810419 | 0.694483 | +0.006362 |
| 91 | [Cal010](../../methods/catalog/Cal010.md) 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.674220 | 0.639258 | 0.653207 | 0.810851 | 0.694384 | +0.006263 |
| 92 | [MeanABC](../../methods/catalog/MeanABC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.679785 | 0.639772 | 0.649763 | 0.808152 | 0.694368 | +0.006248 |
| 93 | [SwapFMPT](../../methods/catalog/SwapFMPT.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677491 | 0.639065 | 0.649940 | 0.810506 | 0.694251 | +0.006130 |
| 94 | [Cross0111](../../methods/catalog/Cross0111.md) 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.678028 | 0.641030 | 0.652570 | 0.804847 | 0.694119 | +0.005998 |
| 95 | [Cal110](../../methods/catalog/Cal110.md) 🟦 05 🟧 | [单主干校准](../../methods/catalog/group-cal.md) | 0.680353 | 0.638811 | 0.646253 | 0.810850 | 0.694067 | +0.005946 |
| 96 | [Cross0110](../../methods/catalog/Cross0110.md) 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.677974 | 0.640941 | 0.652587 | 0.804551 | 0.694013 | +0.005893 |
| 97 | [Gate1011](../../methods/catalog/Gate1011.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.677277 | 0.639408 | 0.653590 | 0.805372 | 0.693912 | +0.005791 |
| 98 | [Cross1011](../../methods/catalog/Cross1011.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.688765 | 0.641424 | 0.642717 | 0.802732 | 0.693909 | +0.005789 |
| 99 | [Obj001](../../methods/catalog/Obj001.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.677578 | 0.639935 | 0.650010 | 0.808112 | 0.693909 | +0.005788 |
| 100 | [Obj011](../../methods/catalog/Obj011.md) 🟧 | [校准目标](../../methods/catalog/group-obj.md) | 0.677302 | 0.639521 | 0.650065 | 0.808414 | 0.693826 | +0.005705 |
| 101 | [OneFMP](../../methods/catalog/OneFMP.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677676 | 0.639596 | 0.647850 | 0.809921 | 0.693761 | +0.005640 |
| 102 | [Cross1010](../../methods/catalog/Cross1010.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.688753 | 0.641406 | 0.642527 | 0.802096 | 0.693696 | +0.005575 |
| 103 | [Gate1010](../../methods/catalog/Gate1010.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.677236 | 0.639300 | 0.653371 | 0.804632 | 0.693635 | +0.005514 |
| 104 | [Gate1111](../../methods/catalog/Gate1111.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681232 | 0.640989 | 0.649141 | 0.803170 | 0.693633 | +0.005512 |
| 105 | [SwapFMP](../../methods/catalog/SwapFMP.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677492 | 0.639065 | 0.647844 | 0.809998 | 0.693600 | +0.005479 |
| 106 | [Cross1111](../../methods/catalog/Cross1111.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.683942 | 0.639966 | 0.645518 | 0.804928 | 0.693588 | +0.005468 |
| 107 | [Mean01](../../methods/catalog/Mean01.md) 🟧 | [群体微调](../../methods/catalog/group-mean.md) | 0.679199 | 0.636116 | 0.650823 | 0.808175 | 0.693578 | +0.005458 |
| 108 | [Mean00](../../methods/catalog/Mean00.md) 🟧 | [群体微调](../../methods/catalog/group-mean.md) | 0.679870 | 0.636151 | 0.650454 | 0.807672 | 0.693537 | +0.005416 |
| 109 | [Cross1110](../../methods/catalog/Cross1110.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.683916 | 0.640011 | 0.645536 | 0.804500 | 0.693491 | +0.005370 |
| 110 | [Gate1110](../../methods/catalog/Gate1110.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.681121 | 0.640898 | 0.649107 | 0.802487 | 0.693404 | +0.005283 |
| 111 | [OneFM](../../methods/catalog/OneFM.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677904 | 0.639597 | 0.645055 | 0.809398 | 0.692988 | +0.004868 |
| 112 | [SumAC](../../methods/catalog/SumAC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.675260 | 0.635199 | 0.653004 | 0.808334 | 0.692949 | +0.004829 |
| 113 | [SwapFM](../../methods/catalog/SwapFM.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.677700 | 0.639081 | 0.645108 | 0.809397 | 0.692822 | +0.004701 |
| 114 | [Dual111](../../methods/catalog/Dual111.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.676869 | 0.635134 | 0.649785 | 0.808272 | 0.692515 | +0.004394 |
| 115 | [Adapter101](../../methods/catalog/Adapter101.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.677078 | 0.634801 | 0.649326 | 0.807775 | 0.692245 | +0.004124 |
| 116 | [Cross0101](../../methods/catalog/Cross0101.md) 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.676058 | 0.638317 | 0.650565 | 0.803709 | 0.692162 | +0.004042 |
| 117 | [Cross0100](../../methods/catalog/Cross0100.md) 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.675994 | 0.638276 | 0.650646 | 0.803414 | 0.692083 | +0.003962 |
| 118 | [Adapter100](../../methods/catalog/Adapter100.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676999 | 0.634703 | 0.648711 | 0.807902 | 0.692079 | +0.003958 |
| 119 | [Batch110](../../methods/catalog/Batch110.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674745 | 0.637083 | 0.647320 | 0.809131 | 0.692070 | +0.003949 |
| 120 | [Batch010](../../methods/catalog/Batch010.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.675303 | 0.636461 | 0.647320 | 0.809131 | 0.692054 | +0.003933 |
| 121 | [Adapter110](../../methods/catalog/Adapter110.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676670 | 0.634495 | 0.649111 | 0.807868 | 0.692036 | +0.003916 |
| 122 | [Adapter111](../../methods/catalog/Adapter111.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676648 | 0.634539 | 0.649023 | 0.807550 | 0.691940 | +0.003820 |
| 123 | [Dual101](../../methods/catalog/Dual101.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.676740 | 0.632450 | 0.650258 | 0.808137 | 0.691896 | +0.003776 |
| 124 | [Adapter011](../../methods/catalog/Adapter011.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676785 | 0.634335 | 0.648871 | 0.807262 | 0.691813 | +0.003693 |
| 125 | [Adapter010](../../methods/catalog/Adapter010.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676752 | 0.634396 | 0.648643 | 0.807432 | 0.691806 | +0.003685 |
| 126 | [Gate1101](../../methods/catalog/Gate1101.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.679093 | 0.638482 | 0.647704 | 0.801708 | 0.691747 | +0.003626 |
| 127 | [Adapter000](../../methods/catalog/Adapter000.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676744 | 0.633998 | 0.648861 | 0.807235 | 0.691709 | +0.003589 |
| 128 | [Batch000](../../methods/catalog/Batch000.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.675305 | 0.636475 | 0.647306 | 0.807637 | 0.691681 | +0.003560 |
| 129 | [Cross1001](../../methods/catalog/Cross1001.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.686669 | 0.638055 | 0.641002 | 0.800975 | 0.691675 | +0.003555 |
| 130 | [Cross1101](../../methods/catalog/Cross1101.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.681506 | 0.637433 | 0.643773 | 0.803912 | 0.691656 | +0.003536 |
| 131 | [Gate1100](../../methods/catalog/Gate1100.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.679067 | 0.638425 | 0.647827 | 0.801246 | 0.691641 | +0.003521 |
| 132 | [Dual110](../../methods/catalog/Dual110.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.676441 | 0.632816 | 0.649382 | 0.807904 | 0.691636 | +0.003515 |
| 133 | [Cross1000](../../methods/catalog/Cross1000.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.686634 | 0.638050 | 0.641152 | 0.800682 | 0.691629 | +0.003509 |
| 134 | [Adapter001](../../methods/catalog/Adapter001.md) 🟧 | [解码器低秩适配](../../methods/catalog/group-adapter.md) | 0.676796 | 0.633808 | 0.648713 | 0.807188 | 0.691626 | +0.003506 |
| 135 | [Set111](../../methods/catalog/Set111.md) 🟦 18 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674895 | 0.636917 | 0.648838 | 0.805834 | 0.691621 | +0.003501 |
| 136 | [PrecisionOLS](../../methods/catalog/PrecisionOLS.md) 项目设计 | [残差回归](../../methods/catalog/group-regression.md) | 0.675209 | 0.633717 | 0.647567 | 0.809905 | 0.691599 | +0.003479 |
| 137 | [Cross1100](../../methods/catalog/Cross1100.md) 🟦 05 🟧 | [跨主干门控](../../methods/catalog/group-cross.md) | 0.681449 | 0.637368 | 0.643884 | 0.803647 | 0.691587 | +0.003467 |
| 138 | [Batch100](../../methods/catalog/Batch100.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674866 | 0.636448 | 0.647306 | 0.807637 | 0.691564 | +0.003443 |
| 139 | [Ridge](../../methods/catalog/Ridge.md) 🟧 | [残差回归](../../methods/catalog/group-regression.md) | 0.676036 | 0.632579 | 0.648320 | 0.809044 | 0.691495 | +0.003374 |
| 140 | [Set011](../../methods/catalog/Set011.md) 🟦 18 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674858 | 0.636327 | 0.648901 | 0.805696 | 0.691446 | +0.003325 |
| 141 | [MeanAC](../../methods/catalog/MeanAC.md) 🟧 | [预测组合](../../methods/catalog/group-correction.md) | 0.675728 | 0.631566 | 0.650876 | 0.807422 | 0.691398 | +0.003277 |
| 142 | [ZeroIntercept](../../methods/catalog/ZeroIntercept.md) 🟧 | [残差回归](../../methods/catalog/group-regression.md) | 0.675202 | 0.634116 | 0.648543 | 0.807333 | 0.691298 | +0.003178 |
| 143 | [Set101](../../methods/catalog/Set101.md) 🟦 18 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674888 | 0.635357 | 0.649108 | 0.805749 | 0.691276 | +0.003155 |
| 144 | [Diff10](../../methods/catalog/Diff10.md) 项目设计 | [潜空间相减](../../methods/catalog/group-latent.md) | 0.689752 | 0.621579 | 0.648194 | 0.805274 | 0.691200 | +0.003079 |
| 145 | [Set010](../../methods/catalog/Set010.md) 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674949 | 0.634304 | 0.649459 | 0.805772 | 0.691121 | +0.003000 |
| 146 | [Set110](../../methods/catalog/Set110.md) 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674987 | 0.634563 | 0.649054 | 0.805824 | 0.691107 | +0.002987 |
| 147 | [Set001](../../methods/catalog/Set001.md) 🟦 18 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674937 | 0.634771 | 0.648953 | 0.805735 | 0.691099 | +0.002979 |
| 148 | [Dual100](../../methods/catalog/Dual100.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.676256 | 0.631091 | 0.649366 | 0.807679 | 0.691098 | +0.002977 |
| 149 | [Set000](../../methods/catalog/Set000.md) 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674918 | 0.633979 | 0.649266 | 0.806054 | 0.691054 | +0.002934 |
| 150 | [Set100](../../methods/catalog/Set100.md) 🟧 | [条件集合](../../methods/catalog/group-set.md) | 0.674944 | 0.633987 | 0.649301 | 0.805825 | 0.691014 | +0.002894 |
| 151 | [Gate1001](../../methods/catalog/Gate1001.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.670526 | 0.634880 | 0.653049 | 0.805482 | 0.690984 | +0.002864 |
| 152 | [Diff11](../../methods/catalog/Diff11.md) 项目设计 | [潜空间相减](../../methods/catalog/group-latent.md) | 0.689344 | 0.623091 | 0.644770 | 0.806247 | 0.690863 | +0.002743 |
| 153 | [Gate1000](../../methods/catalog/Gate1000.md) 🟧 | [门控消融](../../methods/catalog/group-gate.md) | 0.670313 | 0.634876 | 0.653096 | 0.805039 | 0.690831 | +0.002710 |
| 154 | [Intercept](../../methods/catalog/Intercept.md) 项目设计 | [残差回归](../../methods/catalog/group-regression.md) | 0.676014 | 0.631239 | 0.647984 | 0.807509 | 0.690686 | +0.002566 |
| 155 | [Mean11](../../methods/catalog/Mean11.md) 🟧 | [群体微调](../../methods/catalog/group-mean.md) | 0.675376 | 0.628807 | 0.650210 | 0.807973 | 0.690592 | +0.002471 |
| 156 | [Mean10](../../methods/catalog/Mean10.md) 🟧 | [群体微调](../../methods/catalog/group-mean.md) | 0.675483 | 0.628410 | 0.650021 | 0.807524 | 0.690360 | +0.002239 |
| 157 | [Sub10](../../methods/catalog/Sub10.md) 项目设计 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.677904 | 0.633190 | 0.645055 | 0.803890 | 0.690010 | +0.001889 |
| 158 | [Sham1](../../methods/catalog/Sham1.md) 🟧 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.677858 | 0.633092 | 0.645150 | 0.803903 | 0.690001 | +0.001881 |
| 159 | [Batch111](../../methods/catalog/Batch111.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674956 | 0.625850 | 0.648404 | 0.810628 | 0.689959 | +0.001839 |
| 160 | [Batch101](../../methods/catalog/Batch101.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674956 | 0.625840 | 0.648629 | 0.810264 | 0.689922 | +0.001802 |
| 161 | [Batch011](../../methods/catalog/Batch011.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674956 | 0.625626 | 0.648404 | 0.810628 | 0.689903 | +0.001783 |
| 162 | [Batch001](../../methods/catalog/Batch001.md) 🟧 | [跨批次残差](../../methods/catalog/group-batch.md) | 0.674956 | 0.625624 | 0.648629 | 0.810264 | 0.689868 | +0.001748 |
| 163 | [Boost001](../../methods/catalog/Boost001.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.674772 | 0.631284 | 0.647165 | 0.804580 | 0.689450 | +0.001330 |
| 164 | [Dual010](../../methods/catalog/Dual010.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.675454 | 0.627924 | 0.647646 | 0.806266 | 0.689322 | +0.001202 |
| 165 | [Dual001](../../methods/catalog/Dual001.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.674814 | 0.625208 | 0.649487 | 0.806875 | 0.689096 | +0.000976 |
| 166 | [Dual011](../../methods/catalog/Dual011.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.674832 | 0.625215 | 0.648857 | 0.807147 | 0.689013 | +0.000892 |
| 167 | [CHAT-GNN_Weighted](../../methods/catalog/CHAT-GNN_Weighted.md) 🟦 05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.679840 | 0.625410 | 0.644520 | 0.806240 | 0.689003 | +0.000882 |
| 168 | [Dual000](../../methods/catalog/Dual000.md) 🟧 | [双分支网络](../../methods/catalog/group-dual.md) | 0.675332 | 0.626629 | 0.647532 | 0.806229 | 0.688931 | +0.000810 |
| 169 | [PairGlobal](../../methods/catalog/PairGlobal.md) 项目设计 | [零剂量校正](../../methods/catalog/group-anchor.md) | 0.673399 | 0.625221 | 0.651334 | 0.805512 | 0.688866 | +0.000746 |
| 170 | [PairBatch](../../methods/catalog/PairBatch.md) 项目设计 | [零剂量校正](../../methods/catalog/group-anchor.md) | 0.672746 | 0.624817 | 0.651334 | 0.805512 | 0.688602 | +0.000482 |
| 171 | [Boost101](../../methods/catalog/Boost101.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.673444 | 0.628158 | 0.647405 | 0.804618 | 0.688407 | +0.000286 |
| 172 | [Effect](../../methods/catalog/Effect.md) 🟧 | [主干与校正](../../methods/catalog/group-core.md) | 0.672101 | 0.624220 | 0.650162 | 0.806920 | 0.688351 | +0.000230 |
| 173 | [Sub01](../../methods/catalog/Sub01.md) 🟧 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.676012 | 0.625412 | 0.646624 | 0.805336 | 0.688346 | +0.000225 |
| 174 | [Boost011](../../methods/catalog/Boost011.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.672332 | 0.627584 | 0.648313 | 0.805017 | 0.688312 | +0.000191 |
| 175 | [CHAT-GNN](../../methods/catalog/CHAT-GNN.md) 🟦 05 | [主干与校正](../../methods/catalog/group-core.md) | 0.683263 | 0.625308 | 0.640196 | 0.804408 | 0.688294 | +0.000173 |
| 176 | [CHAT-GNN_Rewired](../../methods/catalog/CHAT-GNN_Rewired.md) 🟦 05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.677148 | 0.625684 | 0.645486 | 0.804798 | 0.688279 | +0.000158 |
| 177 | [LatentAdditive (Base)](../../methods/catalog/Base.md) 🟦 11 | [主干与校正](../../methods/catalog/group-core.md) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | +0.000000 |
| 178 | [Sub00](../../methods/catalog/Sub00.md) 项目设计 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | −0.000000 |
| 179 | [Sham0](../../methods/catalog/Sham0.md) 🟧 | [条件间变异](../../methods/catalog/group-subspace.md) | 0.674947 | 0.625153 | 0.646955 | 0.805283 | 0.688084 | −0.000036 |
| 180 | [CHAT-GNN_Effect](../../methods/catalog/CHAT-GNN_Effect.md) 🟦 05 🟧 | [主干与校正](../../methods/catalog/group-core.md) | 0.678004 | 0.622603 | 0.643195 | 0.807107 | 0.687727 | −0.000393 |
| 181 | [Boost111](../../methods/catalog/Boost111.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.671778 | 0.625707 | 0.648135 | 0.805017 | 0.687659 | −0.000461 |
| 182 | [CHAT-GNN_Self](../../methods/catalog/CHAT-GNN_Self.md) 🟦 05 | [图机制对照](../../methods/catalog/group-graph.md) | 0.676502 | 0.625627 | 0.639654 | 0.804877 | 0.686665 | −0.001455 |
| 183 | [Diff00](../../methods/catalog/Diff00.md) 项目设计 | [潜空间相减](../../methods/catalog/group-latent.md) | 0.677177 | 0.621639 | 0.641442 | 0.804391 | 0.686162 | −0.001958 |
| 184 | [Diff01](../../methods/catalog/Diff01.md) 项目设计 | [潜空间相减](../../methods/catalog/group-latent.md) | 0.676006 | 0.622840 | 0.622784 | 0.805547 | 0.681794 | −0.006327 |
| 185 | [Boost110](../../methods/catalog/Boost110.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.646204 | 0.615029 | 0.627331 | 0.800615 | 0.672295 | −0.015826 |
| 186 | [Boost010](../../methods/catalog/Boost010.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.645980 | 0.616352 | 0.624540 | 0.800109 | 0.671745 | −0.016375 |
| 187 | [Boost100](../../methods/catalog/Boost100.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.648171 | 0.615477 | 0.627849 | 0.795248 | 0.671686 | −0.016434 |
| 188 | [Boost000](../../methods/catalog/Boost000.md) 🟧 | [提升树](../../methods/catalog/group-boost.md) | 0.648334 | 0.618239 | 0.625047 | 0.793231 | 0.671213 | −0.016908 |
| 189 | [CellMPT](../../methods/catalog/CellMPT.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.607303 | 0.640023 | 0.603820 | 0.812578 | 0.665931 | −0.022189 |
| 190 | [MPT](../../methods/catalog/MPT.md) 🟧 | [主干对照](../../methods/catalog/group-control.md) | 0.607013 | 0.639473 | 0.562240 | 0.809127 | 0.654463 | −0.033657 |
| 191 | [SwapMPT](../../methods/catalog/SwapMPT.md) 🟧 | [条件内变异](../../methods/catalog/group-cell.md) | 0.607218 | 0.639304 | 0.561313 | 0.809183 | 0.654254 | −0.033866 |
| 192 | [PairOne](../../methods/catalog/PairOne.md) 项目设计 | [零剂量校正](../../methods/catalog/group-anchor.md) | 0.309002 | 0.263490 | 0.651741 | 0.778482 | 0.500679 | −0.187442 |


## 读表范围

全部配置可从 55,296 条方向与种子记录重新汇总。仅四个重点模型和六类基线随附逐基因效应向量。其他配置的逐基因向量、原始训练矩阵与历史权重未随本仓库发布。重复使用同一批测试结果进行选型，排名只作探索性比较。
