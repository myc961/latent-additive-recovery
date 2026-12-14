# 早期试验 · 26 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

结构、预训练、传统回归、路由与单步策略梯度。 早期初筛 · 1 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [TaylorNet_INR](early-TaylorNet_INR.md) 🟦 03、06 | 八条件标签图 → 0 至 3 阶拉普拉斯滤波 → 32 维修正。冻结后接正弦校正头。 | [TaylorNet](early-TaylorNet.md) |
| [Residual_INR](early-Residual_INR.md) 🟦 03 🟧 | 交互投影 → 10 维特征投影 + 6 维基因嵌入 → 正弦网络修正残差。 | [Residual](early-Residual.md) |
| [NoContrast](early-NoContrast.md) 🟦 03 | 屏蔽六列 → 拼接基因嵌入 → 正弦校正。 | [INR](INR.md) |
| [Residual_Effect_INR](early-Residual_Effect_INR.md) 🟦 03 🟧 | 交互投影与组均值损失 → 10 维特征投影 + 6 维基因嵌入 → 正弦网络修正残差。 | [Residual_Effect](early-Residual_Effect.md) |
| [All](early-All.md) 🟦 18 🟧 | 交互投影 R + 门控集合注意力 G + FiLM 缩放和平移。 | [Residual_GateSet](early-Residual_GateSet.md) |
| [Polynormer_INR](early-Polynormer_INR.md) 🟦 03、04 | 八条件标签图 → 两层局部乘性注意力 → 单头全图线性注意力。冻结后接正弦校正头。 | [Polynormer](early-Polynormer.md) |
| [TaylorNet](early-TaylorNet.md) 🟦 06 | 八条件标签图 → 0 至 3 阶拉普拉斯滤波 → 32 维修正。 | [LatentAdditive (Base)](Base.md) |
| [Residual](early-Residual.md) 🟧 | 靶点开关 a、b、c → 三对乘积与三元乘积 → 无偏置线性投影。 | [LatentAdditive (Base)](Base.md) |
| [Trees](early-Trees.md) 🟧 | 与早期 Ridge 相同的 10 维输入 → 48 棵极端随机树。 | [Ridge (10 维特征)](early-Ridge.md) |
| [Deep](early-Deep.md) 🟧 | 潜变量相加 → 32→64→32 的 GELU 残差块 → 解码。 | [LatentAdditive (Base)](Base.md) |
| [DeepScale](early-DeepScale.md) 🟦 07 🟧 | 逐基因缩放 → 编码相加 → 两层 GELU 残差块。 | [Deep](early-Deep.md) |
| [GateSet](early-GateSet.md) 🟦 18 | 16 维靶点嵌入 → 单头自注意力 → 逐维门控 → 活跃靶点均值。 | [LatentAdditive (Base)](Base.md) |
| [NoGene](early-NoGene.md) 🟦 03 | 10 维特征投影 + 零向量 → 正弦校正。 | [INR](INR.md) |
| [Scale](early-Scale.md) 🟦 07 | 2,000 个可学习系数 → 对照编码器。 | [LatentAdditive (Base)](Base.md) |
| [Router](early-Router.md) 🟧 | 10 维训练特征 → 24 单元 GELU 隐层 → 四路 Softmax。 | [Uniform](early-Uniform.md) |
| [Policy](early-Policy.md) 🟧 | 与 Router 共用候选和路由器结构 → 按概率抽一个动作 → 单步策略梯度。 | [Router](early-Router.md) |
| [FiLM](early-FiLM.md) 🟧 | 三位扰动标签 → 32 维缩放与 32 维平移。 | [LatentAdditive (Base)](Base.md) |
| [Mask](early-Mask.md) 🟦 01 | 随机遮挡 20% 表达项 → 训练 10 轮去噪 → 整体微调。 | [LatentAdditive (Base)](Base.md) |
| [Residual_GateSet](early-Residual_GateSet.md) 🟦 18 🟧 | 两两及三元交互投影 R + 活跃靶点门控注意力 G。 | [Residual](early-Residual.md) |
| [Polynormer](early-Polynormer.md) 🟦 04 | 八条件标签图 → 两层局部乘性注意力 → 单头全图线性注意力。 | [LatentAdditive (Base)](Base.md) |
| [Residual_Effect](early-Residual_Effect.md) 🟧 | 组合交互投影 → 解码 → 增加小批组均值损失。 | [Residual](early-Residual.md) |
| [Retrieval](early-Retrieval.md) 🟦 08 | 10 维标准化输入 → 检索 16 个近邻 → 保留有效的最近 8 个。 | [Ridge (10 维特征)](early-Ridge.md) |
| [PMAE_INR](early-PMAE_INR.md) 🟦 02、03 | 同批最多七类非对照训练效应 → 16 维投影 → 掩码与 MLP-Mixer。冻结后接正弦校正头。 | [PMAE](early-PMAE.md) |
| [Ridge (10 维特征)](early-Ridge.md) 🟧 | 10 维标准化训练特征 → 岭回归 → 逐基因相加。 | [LatentAdditive (Base)](Base.md) |
| [PMAE](early-PMAE.md) 🟦 02 | 同批最多七类非对照训练效应 → 16 维投影 → 掩码与 MLP-Mixer。 | [LatentAdditive (Base)](Base.md) |
| [Uniform](early-Uniform.md) 项目设计 | 四个候选 → 固定等权平均。 | [LatentAdditive (Base)](Base.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [TaylorNet_INR](early-TaylorNet_INR.md) 🟦 03、06 | 0.697793 | 0.648630 | 0.643008 | 0.807713 | 0.699286 | +0.011495 |
| [Residual_INR](early-Residual_INR.md) 🟦 03 🟧 | 0.687024 | 0.648705 | 0.645564 | 0.808654 | 0.697487 | +0.009696 |
| [NoContrast](early-NoContrast.md) 🟦 03 | 0.689550 | 0.648809 | 0.639470 | 0.807301 | 0.696282 | +0.008492 |
| [Residual_Effect_INR](early-Residual_Effect_INR.md) 🟦 03 🟧 | 0.687165 | 0.648256 | 0.633196 | 0.808707 | 0.694331 | +0.006540 |
| [All](early-All.md) 🟦 18 🟧 | 0.683552 | 0.629072 | 0.651896 | 0.808551 | 0.693268 | +0.005477 |
| [Polynormer_INR](early-Polynormer_INR.md) 🟦 03、04 | 0.684007 | 0.647072 | 0.632400 | 0.808011 | 0.692872 | +0.005082 |
| [TaylorNet](early-TaylorNet.md) 🟦 06 | 0.688937 | 0.626538 | 0.643872 | 0.806142 | 0.691372 | +0.003582 |
| [Residual](early-Residual.md) 🟧 | 0.680337 | 0.628117 | 0.647926 | 0.807483 | 0.690966 | +0.003175 |
| [Trees](early-Trees.md) 🟧 | 0.683856 | 0.630040 | 0.641294 | 0.807701 | 0.690723 | +0.002932 |
| [Deep](early-Deep.md) 🟧 | 0.682788 | 0.628790 | 0.642276 | 0.806803 | 0.690164 | +0.002373 |
| [DeepScale](early-DeepScale.md) 🟦 07 🟧 | 0.689189 | 0.626079 | 0.638713 | 0.806211 | 0.690048 | +0.002257 |
| [GateSet](early-GateSet.md) 🟦 18 | 0.682142 | 0.625644 | 0.644321 | 0.807894 | 0.690000 | +0.002210 |
| [NoGene](early-NoGene.md) 🟦 03 | 0.680093 | 0.627869 | 0.643464 | 0.807770 | 0.689799 | +0.002008 |
| [Scale](early-Scale.md) 🟦 07 | 0.686237 | 0.626815 | 0.636875 | 0.807139 | 0.689267 | +0.001476 |
| [Router](early-Router.md) 🟧 | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [Policy](early-Policy.md) 🟧 | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [FiLM](early-FiLM.md) 🟧 | 0.687187 | 0.626954 | 0.634579 | 0.802552 | 0.687818 | +0.000027 |
| [Mask](early-Mask.md) 🟦 01 | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |
| [Residual_GateSet](early-Residual_GateSet.md) 🟦 18 🟧 | 0.679498 | 0.628066 | 0.633035 | 0.807442 | 0.687010 | −0.000781 |
| [Polynormer](early-Polynormer.md) 🟦 04 | 0.677418 | 0.624010 | 0.633643 | 0.804670 | 0.684935 | −0.002856 |
| [Residual_Effect](early-Residual_Effect.md) 🟧 | 0.673860 | 0.627278 | 0.631980 | 0.806422 | 0.684885 | −0.002906 |
| [Retrieval](early-Retrieval.md) 🟦 08 | 0.675201 | 0.619324 | 0.636762 | 0.805628 | 0.684229 | −0.003562 |
| [PMAE_INR](early-PMAE_INR.md) 🟦 02、03 | 0.681610 | 0.648922 | 0.591194 | 0.807844 | 0.682393 | −0.005398 |
| [Ridge (10 维特征)](early-Ridge.md) 🟧 | 0.665745 | 0.624354 | 0.618536 | 0.806796 | 0.678858 | −0.008933 |
| [PMAE](early-PMAE.md) 🟦 02 | 0.675467 | 0.628777 | 0.590656 | 0.805228 | 0.675032 | −0.012759 |
| [Uniform](early-Uniform.md) 项目设计 | 0.573620 | 0.538317 | 0.624063 | 0.747388 | 0.620847 | −0.066944 |
