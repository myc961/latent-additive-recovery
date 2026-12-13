# 补充实验与推理成本对照

[完整排名](README.md) · [未取整记录](all-scores.csv) · [首页](../../README.md)

点击下表配置名可查模块、公式、论文来源、代码和配对分差。[按模块类型查找](../../methods/catalog/README.md) · [常用组合拆解](../../methods/modules.md)

各节第一行给出对应的原版分数，其余行列出同协议、相同种子范围内的分差。缺少任一设置就不计算四项均分。三种子为 1905、1906、1907，单种子为 1905。早期 Ridge 使用 10 维特征，后期同名配置采用条件残差回归。早期已有六种子版本的相同配置不重复统计。

## 单种子初筛

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 均分 | 平均变化 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版 LatentAdditive | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | +0.000000 |
| [TaylorNet_INR](../../methods/catalog/early-TaylorNet_INR.md) | +0.018104 | +0.021647 | +0.004901 | +0.001329 | 0.699286 | +0.011495 |
| [Residual_INR](../../methods/catalog/early-Residual_INR.md) | +0.007335 | +0.021721 | +0.007457 | +0.002269 | 0.697487 | +0.009696 |
| [NoContrast](../../methods/catalog/early-NoContrast.md) | +0.009862 | +0.021825 | +0.001363 | +0.000917 | 0.696282 | +0.008492 |
| [Residual_Effect_INR](../../methods/catalog/early-Residual_Effect_INR.md) | +0.007476 | +0.021273 | −0.004911 | +0.002323 | 0.694331 | +0.006540 |
| [All](../../methods/catalog/early-All.md) | +0.003863 | +0.002089 | +0.013789 | +0.002167 | 0.693268 | +0.005477 |
| [Polynormer_INR](../../methods/catalog/early-Polynormer_INR.md) | +0.004318 | +0.020089 | −0.005707 | +0.001627 | 0.692872 | +0.005082 |
| [TaylorNet](../../methods/catalog/early-TaylorNet.md) | +0.009248 | −0.000445 | +0.005765 | −0.000242 | 0.691372 | +0.003582 |
| [Residual](../../methods/catalog/early-Residual.md) | +0.000648 | +0.001134 | +0.009819 | +0.001099 | 0.690966 | +0.003175 |
| [Trees](../../methods/catalog/early-Trees.md) | +0.004167 | +0.003057 | +0.003187 | +0.001317 | 0.690723 | +0.002932 |
| [Deep](../../methods/catalog/early-Deep.md) | +0.003099 | +0.001806 | +0.004169 | +0.000419 | 0.690164 | +0.002373 |
| [DeepScale](../../methods/catalog/early-DeepScale.md) | +0.009500 | −0.000904 | +0.000606 | −0.000174 | 0.690048 | +0.002257 |
| [GateSet](../../methods/catalog/early-GateSet.md) | +0.002453 | −0.001339 | +0.006214 | +0.001510 | 0.690000 | +0.002210 |
| [NoGene](../../methods/catalog/early-NoGene.md) | +0.000404 | +0.000886 | +0.005357 | +0.001385 | 0.689799 | +0.002008 |
| [Scale](../../methods/catalog/early-Scale.md) | +0.006549 | −0.000169 | −0.001232 | +0.000755 | 0.689267 | +0.001476 |
| [Router](../../methods/catalog/early-Router.md) | +0.000263 | +0.001494 | +0.003827 | +0.000318 | 0.689266 | +0.001475 |
| [Policy](../../methods/catalog/early-Policy.md) | +0.000311 | +0.001423 | +0.003758 | +0.000322 | 0.689244 | +0.001453 |
| [FiLM](../../methods/catalog/early-FiLM.md) | +0.007498 | −0.000029 | −0.003528 | −0.003832 | 0.687818 | +0.000027 |
| [Mask](../../methods/catalog/early-Mask.md) | −0.011079 | −0.006671 | +0.016005 | +0.001235 | 0.687663 | −0.000128 |
| [Residual_GateSet](../../methods/catalog/early-Residual_GateSet.md) | −0.000191 | +0.001083 | −0.005072 | +0.001058 | 0.687010 | −0.000781 |
| [Polynormer](../../methods/catalog/early-Polynormer.md) | −0.002271 | −0.002973 | −0.004464 | −0.001714 | 0.684935 | −0.002856 |
| [Residual_Effect](../../methods/catalog/early-Residual_Effect.md) | −0.005829 | +0.000295 | −0.006127 | +0.000038 | 0.684885 | −0.002906 |
| [Retrieval](../../methods/catalog/early-Retrieval.md) | −0.004488 | −0.007659 | −0.001345 | −0.000756 | 0.684229 | −0.003562 |
| [PMAE_INR](../../methods/catalog/early-PMAE_INR.md) | +0.001921 | +0.021938 | −0.046913 | +0.001460 | 0.682393 | −0.005398 |
| [Ridge (10 维特征)](../../methods/catalog/early-Ridge.md) | −0.013944 | −0.002630 | −0.019571 | +0.000412 | 0.678858 | −0.008933 |
| [PMAE](../../methods/catalog/early-PMAE.md) | −0.004222 | +0.001794 | −0.047451 | −0.001156 | 0.675032 | −0.012759 |
| [Uniform](../../methods/catalog/early-Uniform.md) | −0.106069 | −0.088666 | −0.014044 | −0.058997 | 0.620847 | −0.066944 |


## 三种子补充

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 均分 | 平均变化 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版 LatentAdditive | 0.679752 | 0.624073 | 0.644654 | 0.805349 | 0.688457 | +0.000000 |
| [CHAT-GNN_SiLU](../../methods/catalog/CHAT-GNN_SiLU.md) | +0.015679 | +0.024648 | −0.000212 | +0.001379 | 0.698830 | +0.010374 |
| [CHAT-GNN_SiLU_NoContrast](../../methods/catalog/CHAT-GNN_SiLU_NoContrast.md) | +0.016194 | +0.024635 | −0.001868 | +0.001148 | 0.698484 | +0.010027 |
| [CHAT-GNN_INR_NoContrast](../../methods/catalog/CHAT-GNN_INR_NoContrast.md) | +0.016581 | +0.024008 | −0.001892 | +0.001334 | 0.698465 | +0.010008 |
| [CHAT-GNN_Effect_SiLU](../../methods/catalog/CHAT-GNN_Effect_SiLU.md) | +0.008759 | +0.023309 | +0.000008 | +0.002821 | 0.697181 | +0.008724 |
| [CHAT-GNN_Effect_INR_NoContrast](../../methods/catalog/CHAT-GNN_Effect_INR_NoContrast.md) | +0.009167 | +0.023756 | −0.001395 | +0.002739 | 0.697024 | +0.008567 |
| [CHAT-GNN_Effect_SiLU_NoContrast](../../methods/catalog/CHAT-GNN_Effect_SiLU_NoContrast.md) | +0.008950 | +0.023649 | −0.001440 | +0.002773 | 0.696940 | +0.008483 |
| [CHAT-GNN_Perm2](../../methods/catalog/CHAT-GNN_Perm2.md) | +0.006468 | +0.005780 | −0.001767 | +0.000707 | 0.691254 | +0.002797 |
| [CHAT-GNN_Perm1](../../methods/catalog/CHAT-GNN_Perm1.md) | +0.005908 | +0.005194 | −0.001457 | +0.001113 | 0.691146 | +0.002689 |
| [CHAT-GNN_INR_NoGene](../../methods/catalog/CHAT-GNN_INR_NoGene.md) | +0.007429 | +0.003555 | −0.006040 | +0.000382 | 0.689788 | +0.001331 |
| [CHAT-GNN_Effect_Perm1](../../methods/catalog/CHAT-GNN_Effect_Perm1.md) | −0.001918 | +0.003003 | −0.001124 | +0.002401 | 0.689048 | +0.000591 |
| [CHAT-GNN_Effect_Perm2](../../methods/catalog/CHAT-GNN_Effect_Perm2.md) | −0.001442 | +0.003057 | −0.001926 | +0.002322 | 0.688960 | +0.000503 |
| [CHAT-GNN_Effect_INR_NoGene](../../methods/catalog/CHAT-GNN_Effect_INR_NoGene.md) | +0.000930 | +0.000793 | −0.003574 | +0.002228 | 0.688551 | +0.000094 |
| [CHAT-GNN_Ridge](../../methods/catalog/CHAT-GNN_Ridge.md) | −0.009923 | −0.000932 | −0.022586 | −0.000296 | 0.680023 | −0.008434 |
| [CHAT-GNN_Effect_Ridge](../../methods/catalog/CHAT-GNN_Effect_Ridge.md) | −0.021104 | −0.003322 | −0.017233 | +0.002020 | 0.678547 | −0.009910 |


## 只做全测

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 均分 | 平均变化 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版 LatentAdditive | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | +0.000000 |
| [Mix_FBSPT](../../methods/catalog/Mix_FBSPT.md) | — | +0.026912 | — | +0.006738 | — | — |
| [Mix_FBS](../../methods/catalog/Mix_FBS.md) | — | +0.026253 | — | +0.005750 | — | — |


## 三份主干对照

每个方向先合并预测再评分。三个原版等权遍历六个种子的全部 20 种三元组合。3∶1∶1 对照把一个大权重和两个小权重分给三个不同的原版种子，遍历 60 种方案。异构对照同一种子内按 3∶1∶1 合并 [原版](../../methods/catalog/Base.md)、[图主干](../../methods/catalog/CHAT-GNN.md)、[群体损失主干](../../methods/catalog/Effect.md)。另对比 [五分支](../../methods/catalog/Pool11111.md) 和 [三分支](../../methods/catalog/Pool11100.md)。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 均分 | 平均变化 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版 LatentAdditive | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | +0.000000 |
| 三个原版等权 | +0.016361 | +0.022041 | +0.008083 | +0.004909 | 0.700969 | +0.012849 |
| 三个原版按 3∶1∶1 加权 | +0.013668 | +0.018358 | +0.006726 | +0.004114 | 0.698837 | +0.010716 |
| 原版、图、群体损失按 3∶1∶1 | +0.009184 | +0.009896 | +0.003711 | +0.002269 | 0.694386 | +0.006265 |
| Pool11111 五分支 | +0.018288 | +0.027097 | +0.005959 | +0.005211 | 0.702259 | +0.014139 |
| Pool11100 三分支 | +0.022345 | +0.027686 | +0.005459 | +0.005398 | 0.703342 | +0.015222 |


## 六份预测先平均

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 均分 | 平均变化 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版六份预测均值 | 0.695631 | 0.653124 | 0.657504 | 0.811450 | 0.704427 | +0.000000 |
| [Mix](../../methods/catalog/Mix.md) | +0.007334 | +0.003389 | +0.001896 | +0.002008 | 0.708084 | +0.003657 |
| [PrecisionShrink](../../methods/catalog/PrecisionShrink.md) | +0.007961 | +0.004641 | +0.000556 | +0.000227 | 0.707773 | +0.003346 |
| [CHAT-GNN_INR](../../methods/catalog/CHAT-GNN_INR.md) | +0.016830 | +0.001403 | −0.005529 | +0.000563 | 0.707744 | +0.003317 |
| [CHAT-GNN_Effect_INR](../../methods/catalog/CHAT-GNN_Effect_INR.md) | +0.011236 | +0.000952 | −0.000827 | +0.001465 | 0.707634 | +0.003206 |
| [Effect_INR](../../methods/catalog/Effect_INR.md) | +0.003584 | +0.001668 | +0.003199 | +0.001696 | 0.706964 | +0.002537 |
| [INR](../../methods/catalog/INR.md) | +0.005754 | +0.001682 | +0.000093 | +0.000565 | 0.706451 | +0.002024 |
| [CHAT-GNN](../../methods/catalog/CHAT-GNN.md) | +0.010552 | +0.000012 | −0.006257 | −0.000871 | 0.705286 | +0.000859 |
| [CHAT-GNN_Effect](../../methods/catalog/CHAT-GNN_Effect.md) | +0.006027 | −0.001289 | −0.003227 | +0.000711 | 0.704983 | +0.000556 |
| [Effect](../../methods/catalog/Effect.md) | −0.002402 | −0.000381 | +0.003766 | +0.000808 | 0.704875 | +0.000448 |


跨种子比较先合并预测再评分。六份原版均值为 0.704427，六份 Mix 为 0.708084，按原始精度相减得到 +0.003657。此项与分别评分再求均值的主表采用不同估计方式。


[单种子方向得分](single-seed.csv) · [三种子与仅全测得分](limited.csv)
