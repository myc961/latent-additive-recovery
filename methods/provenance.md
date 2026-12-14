# LatentAdditive 改动的出处与创新点

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](origins.md) · [强化学习与预训练](origins.md#training)

类别行汇总该类成员涉及的来源。具体配置的标记见各行链接。

[CellFMPT、Tune001、S 的论文依据与设计沿革](cts/README.md) · [四种组合消融](cts/results.md) · [训练曲线](cts/curves.md)

[首页](../README.md) · [P、R、S 七项实验](prs/README.md) · [历史 234 项逐个查](catalog/README.md) · [逐项来源 CSV](catalog/configurations.csv) · [代码节选](implementation/README.md)

**如何理解这里的创新点。** 下面分开列出借用的思想、为三靶还原单靶设计的计算步骤，以及能检验这一步的对照。配置名只标识本项目的实现。调整超参数、关掉分支、固定加权或选出较高的分数，本身不构成架构创新。尚未完成全面的新颖性检索，无法据此宣称任何一项是首次提出。

## 从主干到七个新配置

[Wu 等的 PerturBench](https://arxiv.org/html/2408.10609v2) 在第 3.3 节将 Latent Additive 列为基线，分别编码起始细胞和干预，在潜空间相加并解码。[本项目适配](Base.md)把三靶组合写成三个可同时开启的标签，分批处理对照，并轮换查询一个单靶。下表的增量均为相对同一原版的四设置六种子平均 ATE-Pearson 绝对变化。

| 模块 | 与早期工作有什么联系 | 本轮具体改动 | 与原版之差 |
| --- | --- | --- | ---: |
| [P 配对保留](prs/README.md#p-配对保留) 项目设计 | [Diff01](catalog/Diff01.md) 给模型预测差分加权 | 改用按搭档配好的训练实测差分。换搭档的结果用作对比特征，逐路校正 | −0.000120 |
| [R 可靠性学习](prs/README.md#r-可靠性学习) 🟧 间接启发 | [EqualShrink](catalog/EqualShrink.md) 按方差收缩，[Gate1010](catalog/Gate1010.md) 对候选加权 | 以可见训练单靶上“差分比主干更准”为逐基因标签，联合训练误差判断和校正 | −0.000118 |
| [S 共享与特异效应](prs/README.md#s-共享与特异效应) 🟧 间接启发 | [Dual111](catalog/Dual111.md) 已经有双分支 | 只监督可见单靶，以三个单靶的模型输出为中心，约束特异修正之和为零 | +0.006957 |
| [PR、PS、RS、PRS](prs/README.md#七种配置怎样训练) 🟧 按分支 | 同一冻结主干，开关决定哪些校正量参与预测 | 四套独立的联合拟合，用来检验互补性。各配置没有独立的同名原论文 | [逐项比较](prs/README.md#平均-ate-pearson) |

**能支持的结论。** S 比原版高，但并未超越三种早期重点改动。[S 对比 Dual111](prs/README.md#和早期相近配置相比)还改变了训练步数上限。要判断两种设计变化分别贡献了多少，需要统一训练上限，再单独改变监督对象和中心化对象。P 和 R 单独加入都未提高总均分。详见[完整边际对照](prs/README.md#保持另外两个开关不变再加一个模块)。

## 早期三个重点方案怎样组成

| 方案 | 外部依据 | 项目贡献与对照 |
| --- | --- | --- |
| [Tune001](Tune001.md) 🟧 | [OCCAM](https://arxiv.org/abs/2611.21959) 的效应监督、[Breiman 的堆叠回归](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 先用条件均值微调，再利用可见单靶验证数据校准模型、偏差和差分候选。相对 Base 提高 0.014151，但与候选一致的 [FBMPT](catalog/FBMPT.md) 比，加入微调只提高 0.000481。 |
| [SumABC](SumABC.md) 🟧 | [PCA 综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/) 的子空间思想、[LoRA](https://arxiv.org/abs/2106.09685) 的低维更新启发 | 将零剂量偏移、条件子空间和双分支残差各自相对原版的修正量加回一次。相对 Base 提高 0.012140，去掉子空间修正后降低 0.007311。多个分支可能重复校正同一误差。 |
| [CellFMPT](CellFMPT.md) 🟧 | [PCA 投影](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/)与[非负组合](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 根据组内细胞波动确定主方向，在主空间与正交补各拟合一套候选权重。相对 Base 提高 0.007887，相对只拟合一套权重的 [FMPT](catalog/FMPT.md) 提高 0.001525。 |

[逐设置的配对分差](../results/ablations.md)说明了为什么不能把相对原版的全部增益都归给最后添加的模块。不同配置可能重新选点或重估权重。

## 29 类历史改动的出处与贡献边界

以下按实验内容分组，不按得分排名。每个类别名都链接到该类的逐项开关、对照和结果。点击具体配置即可核对使用的文献、参数、公式、训练目标与实现。引用是该类涉及的依据，只有实际启用了对应模块的变体才使用该做法。

### 主干、差分与残差

| 类别及配置数 | 论文或项目依据 | 实际改变的部分 | 性质 |
| --- | --- | --- | --- |
| [主干与校正（8）](catalog/group-core.md) 🟦 🟧 | [PerturBench](https://arxiv.org/html/2408.10609v2)、[CHAT-GNN](https://arxiv.org/abs/2503.00578)、[OCCAM](https://arxiv.org/abs/2611.21959)、[TabINR](https://arxiv.org/abs/2510.01136) | 把三位靶点标签组成八节点条件图，仅相差一个靶点时连边。另测条件均值损失与逐基因残差头。三个开关单独和组合比较，原版也计入。 | 模型与目标适配 |
| [图机制对照（6）](catalog/group-graph.md) 🟦 | [CHAT-GNN 通道注意力](https://arxiv.org/abs/2503.00578) | 保持计算框架，换成固定重连、只传自身，或改变误差的分组权重。用于区分邻接关系与损失加权的影响。 | 机制对照 |
| [偏差校正（8）](catalog/group-bias.md) 🟦 🟧 | [去掉基因标识的试验](catalog/CHAT-GNN_INR_NoGene.md) | 将可见单靶的平均训练残差加回预测，再比较固定系数与验证缩放。检验更简单的共同偏移能否解释部分收益。 | 简化对照 |
| [零剂量校正（3）](catalog/group-anchor.md) 项目设计 | 项目内的[零剂量输出](catalog/PairGlobal.md) | 同批对照分别以单靶和零剂量输入，扣减模型在零剂量下的非零偏移，比较固定比例、跨批比例与分批比例。 | 输出校正 |
| [差分校正（5）](catalog/group-precision.md) 🟧 | [方差收缩](https://doi.org/10.2202/1544-6115.1027)和[逆方差加权](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) | 对同批双靶、三靶差分比较等权、按精度加权和向主干收缩。EqualShrink 先等权合并，再按方差收缩。 | 统计校正 |
| [残差回归（6）](catalog/group-regression.md) 🟧 | [岭回归](https://doi.org/10.1080/00401706.1970.10488634)和普通最小二乘 | 将预测残差按靶点出现情况回归。分别切换精度权重、截距与正则项。只有 Ridge、PrecisionRidge、ZeroIntercept 含岭惩罚。 | 统计对照 |
| [跨批次残差（8）](catalog/group-batch.md) 🟧 | [分组估计与合并估计](https://mc-stan.org/learn-stan/case-studies/pool-binary-trials.html) | 比较每批独立与跨批共享的残差系数，并切换两两交互、批次偏移。单批次数据无法检验跨批共享的价值。 | 统计校正 |
| [潜空间相减（4）](catalog/group-latent.md) 项目设计 | [PerturBench 的潜空间加法](https://arxiv.org/html/2408.10609v2) | 比较先减剂量编码再解码、先解码再减模型预测两种顺序，同时检验固定系数与逐路门控。没有直接相减实测训练值。 | 机制对照 |
| [解码器低秩适配（8）](catalog/group-adapter.md) 🟧 | [LoRA](https://arxiv.org/abs/2106.09685) 的低秩更新 | 冻结原版，按末层特征的条件均值学习低秩线性修正，切换秩、偏置和额外配对差分监督。 | 结构适配 |
| [双分支网络（8）](catalog/group-dual.md) 🟧 | [LoRA 的低维思路](https://arxiv.org/abs/2106.09685)与本项目的[偏差校正](catalog/group-bias.md) | 用对照特征拟合共同偏移，条件与对照特征之差拟合特异修正。比较共享分支、非线性和中心化。这里的独立双头不等同于 LoRA 权重更新。 | 分支设计 |

### 训练目标、集合与门控

| 类别及配置数 | 论文或项目依据 | 实际改变的部分 | 性质 |
| --- | --- | --- | --- |
| [群体微调（4）](catalog/group-mean.md) 🟧 | [OCCAM](https://arxiv.org/abs/2611.21959) 的效应监督与[参数平均](https://openreview.net/pdf?id=2M9CUnYnBA) | 从同折检查点按条件均值微调 40 步，比较按组等权与按细胞数加权、当前参数与指数平均参数。 | 训练目标 |
| [条件集合（8）](catalog/group-set.md) 🟦 🟧 | [Deep Sets](https://arxiv.org/abs/1703.06114)、[Set Transformer](https://proceedings.mlr.press/v97/lee19d.html) | 将可见条件作为集合元素，以目标原版预测查询这些条件，分别检验标签关系、不确定度和单头注意力。 | 集合表示 |
| [门控消融（16）](catalog/group-gate.md) 🟧 | [局部专家混合](https://doi.org/10.1162/neco.1991.3.1.79)、[Noise2Noise](https://proceedings.mlr.press/v80/lehtinen18a.html) | 为多路候选学习全局或逐基因权重，比较差分、背景均值和方向损失。全测使用训练单靶分半互换，避免用同一半的均值同时作输入和答案。 | 融合与监督 |
| [跨主干门控（12）](catalog/group-cross.md) 🟦 🟧 | [Gate](catalog/group-gate.md)、[条件图和效应损失](catalog/group-core.md) | 改变产生候选的主干，重新构造同一类候选。方向损失与主干条件均值损失是两个独立开关。 | 跨主干对照 |
| [提升树（8）](catalog/group-boost.md) 🟧 | [梯度提升](https://doi.org/10.1214/aos/1013203451) | 把门控实验的特征交给直方图提升树，比较直接预测效应与预测原版误差，并检查差分、背景信息的作用。 | 非神经网络对照 |
| [验证选型（1）](catalog/group-select.md) 🟧 | [16 种 Gate 配置](catalog/group-gate.md) | 按每折每种子的验证误差选一个门控版本。复用验证集可能高估选择效果。 | 模型选择 |

### 校准、投影与预测组合

| 类别及配置数 | 论文或项目依据 | 实际改变的部分 | 性质 |
| --- | --- | --- | --- |
| [验证集组合（4）](catalog/group-mix.md) 🟧 | [Breiman 非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 在可见单靶验证集拟合非负、和为 1 的权重。改变候选集，分别检查两类差分与全测单靶均值的作用。 | 验证校准 |
| [内层校准（2）](catalog/group-inner.md) 🟧 | [Mix](catalog/Mix.md) 和模拟隐藏 | 在代理单靶上比较只排除残差来源与重新训练内层主干的区别。用于检查代理单靶已经被主干看过的影响。 | 校准对照 |
| [主干对照（3）](catalog/group-control.md) 🟧 | [非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 分别去掉主干预测或共享偏差候选，保留训练条件均值与差分，检查神经主干提供的额外信息。 | 必要性对照 |
| [单主干校准（6）](catalog/group-cal.md) 🟦 🟧 | [主干与校正](catalog/group-core.md)、[非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 每次使用一份主干，切换图分支、条件均值监督和偏差候选，再按折重新拟合验证权重。 | 主干与校准 |
| [校准目标（6）](catalog/group-obj.md) 🟧 | [非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)与本项目的目标函数对照 | 在拟合权重时比较跨基因中心化、逆方差加权和共享偏差候选，推断时仍对原尺度预测加权。 | 损失对照 |
| [微调后单主干校准（8）](catalog/group-tune.md) 🟧 | [Mean 微调](catalog/group-mean.md)、[FBMPT](catalog/FBMPT.md) | 先微调预测均值，再重新校准候选。与未微调但候选一致的版本配对，检验仅增加微调的收益。 | 分阶段训练 |
| [条件间变异（6）](catalog/group-subspace.md) 🟧 | [PCA 综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/) | 用已测条件的平均效应确定子空间，在空间内外分别缩放。校准时排除相应代理查询，检查中心选择与收缩作用。 | 条件间投影 |
| [条件内变异（10）](catalog/group-cell.md) 🟧 | [PCA 综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/)、[非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 用训练细胞相对同批同组均值的波动确定主方向，对投影空间和正交补分别拟合权重。与按条件均值建空间的 Sub 分开。 | 条件内投影 |
| [预测组合（8）](catalog/group-correction.md) 🟧 | [PairGlobal](catalog/PairGlobal.md)、[Sub11](catalog/Sub11.md)、[Dual111](catalog/Dual111.md) | 先从每个分支预测中减一次原版，再把增量求和或平均，加回一份原版。检查是否重复修正同一误差。 | 固定后处理 |
| [预测等权集成（26）](catalog/group-pool.md) 🟦 🟧 | [五个已训练或校准的候选](modules.md#pool-的五个候选) | 分别取两个至五个预测向量，等权平均后再评分。26 个组合没有新增训练，最佳组合是查看结果后选出的。 | 预测集成 |

### 补充实验

| 类别及配置数 | 论文或项目依据 | 实际改变的部分 | 性质 |
| --- | --- | --- | --- |
| [早期试验（26）](catalog/group-early.md) 🟦 🟧 | [26 项逐项出处](catalog/group-early.md)，另见下方分类 | 单种子初筛，分别实验交互投影、注意力、掩码预训练、检索和单步策略等。只用于生成候选假设。 | 初筛 |
| [图分支消融（14）](catalog/group-graph-head.md) 🟦 🟧 | [CHAT-GNN](https://arxiv.org/abs/2503.00578)、[TabINR](https://arxiv.org/abs/2510.01136) | 在图主干后改变激活函数、差分输入和基因标识，并以线性头作对照。这里只覆盖三种子。 | 结构消融 |
| [仅全测（2）](catalog/group-full.md) 🟧 | [非负堆叠](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf)、[Mix](catalog/Mix.md) | 两种配置都使用目标单靶训练均值，比较再加入双靶和三靶差分的作用。零测没有该输入，不报告零测结果。 | 仅全测对照 |

前 26 类共 192 项，均有四设置六种子。其余 42 项中，26 项为单种子，14 项为三种子，2 项只做全测。新七项单独列示，未改写历史排名。各项分数对比都要对齐数据集、设置、目标和种子，多次使用同一测试集的排名只能作探索性比较。

## 早期 26 个试验各借用了什么

下面保留配置表中的 s/ 前缀。组合只借用对应思想，具体训练范围见各页。例子包括给条件表做掩码、在八个条件上做图滤波、用单步策略选择预测候选。三者都不能表述为整篇原论文的任务复现。

| 初筛配置 | 来源与相关思想 | 在本任务中的改法 |
| --- | --- | --- |
| [s/All](catalog/early-All.md) 🟦 18 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[Set Transformer（2019）](https://proceedings.mlr.press/v97/lee19d.html)、[FiLM（2017，预印本）](https://arxiv.org/abs/1709.07871) | 交互投影 R + 门控集合注意力 G + FiLM 缩放和平移。 |
| [s/Deep](catalog/early-Deep.md) 🟧 | [ResNet（2015，预印本）](https://arxiv.org/abs/1512.03385) | 潜变量相加 → 32→64→32 的 GELU 残差块 → 解码。 |
| [s/DeepScale](catalog/early-DeepScale.md) 🟦 07 🟧 | [RealMLP（2024）](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html)、[ResNet（2015，预印本）](https://arxiv.org/abs/1512.03385) | 逐基因缩放 → 编码相加 → 两层 GELU 残差块。 |
| [s/FiLM](catalog/early-FiLM.md) 🟧 | [FiLM（2017，预印本）](https://arxiv.org/abs/1709.07871) | 三位扰动标签 → 32 维缩放与 32 维平移。 |
| [s/GateSet](catalog/early-GateSet.md) 🟦 18 | [Set Transformer（2019）](https://proceedings.mlr.press/v97/lee19d.html)、门控为项目设计 | 16 维靶点嵌入 → 单头自注意力 → 逐维门控 → 活跃靶点均值。 |
| [s/Mask](catalog/early-Mask.md) 🟦 01 | [ReMasker（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 随机遮挡 20% 表达项 → 训练 10 轮去噪 → 整体微调。 |
| [s/NoContrast](catalog/early-NoContrast.md) 🟦 03 | [TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的本地消融 | 屏蔽六列 → 拼接基因嵌入 → 正弦校正。 |
| [s/NoGene](catalog/early-NoGene.md) 🟦 03 | [TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) 的本地消融 | 10 维特征投影 + 零向量 → 正弦校正。 |
| [s/PMAE](catalog/early-PMAE.md) 🟦 02 | [PMAE（2025）](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 同批最多七类非对照训练效应 → 16 维投影 → 掩码与 MLP-Mixer。 |
| [s/PMAE_INR](catalog/early-PMAE_INR.md) 🟦 02、03 | [PMAE（2025）](https://ojs.aaai.org/index.php/AAAI/article/view/33967)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) | 同批最多七类非对照训练效应 → 16 维投影 → 掩码与 MLP-Mixer。冻结后接正弦校正头。 |
| [s/Policy](catalog/early-Policy.md) 🟧 | [REINFORCE（1992）](https://link.springer.com/article/10.1007/BF00992696) | 与 Router 共用候选和路由器结构 → 按概率抽一个动作 → 单步策略梯度。 |
| [s/Polynormer](catalog/early-Polynormer.md) 🟦 04 | [Polynormer（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 八条件标签图 → 两层局部乘性注意力 → 单头全图线性注意力。 |
| [s/Polynormer_INR](catalog/early-Polynormer_INR.md) 🟦 03、04 | [Polynormer（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) | 八条件标签图 → 两层局部乘性注意力 → 单头全图线性注意力。冻结后接正弦校正头。 |
| [s/Residual](catalog/early-Residual.md) 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/) | 靶点开关 a、b、c → 三对乘积与三元乘积 → 无偏置线性投影。 |
| [s/Residual_Effect](catalog/early-Residual_Effect.md) 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1)、组均值项为项目设计 | 组合交互投影 → 解码 → 增加小批组均值损失。 |
| [s/Residual_Effect_INR](catalog/early-Residual_Effect_INR.md) 🟦 03 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[OCCAM（2026，预印本）](https://arxiv.org/html/2611.21959v1)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) | 交互投影与组均值损失 → 10 维特征投影 + 6 维基因嵌入 → 正弦网络修正残差。 |
| [s/Residual_GateSet](catalog/early-Residual_GateSet.md) 🟦 18 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[Set Transformer（2019）](https://proceedings.mlr.press/v97/lee19d.html) | 两两及三元交互投影 R + 活跃靶点门控注意力 G。 |
| [s/Residual_INR](catalog/early-Residual_INR.md) 🟦 03 🟧 | [AttentionPert（2024）](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211811/)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) | 交互投影 → 10 维特征投影 + 6 维基因嵌入 → 正弦网络修正残差。 |
| [s/Retrieval](catalog/early-Retrieval.md) 🟦 08 | [TabR（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) 的检索思路，距离规则为项目设计 | 10 维标准化输入 → 检索 16 个近邻 → 保留有效的最近 8 个。 |
| [s/Ridge](catalog/early-Ridge.md) 🟧 | [Ridge regression（1970）](https://doi.org/10.1080/00401706.1970.10488634) | 10 维标准化训练特征 → 岭回归 → 逐基因相加。 |
| [s/Router](catalog/early-Router.md) 🟧 | [Adaptive Mixtures of Local Experts（1991）](https://doi.org/10.1162/neco.1991.3.1.79) | 10 维训练特征 → 24 单元 GELU 隐层 → 四路 Softmax。 |
| [s/Scale](catalog/early-Scale.md) 🟦 07 | [RealMLP（2024）](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 2,000 个可学习系数 → 对照编码器。 |
| [s/TaylorNet](catalog/early-TaylorNet.md) 🟦 06 | [TaylorNet（2024）](https://doi.org/10.1016/j.neucom.2024.128358) | 八条件标签图 → 0 至 3 阶拉普拉斯滤波 → 32 维修正。 |
| [s/TaylorNet_INR](catalog/early-TaylorNet_INR.md) 🟦 03、06 | [TaylorNet（2024）](https://doi.org/10.1016/j.neucom.2024.128358)、[TabINR（2025，预印本）](https://arxiv.org/abs/2510.01136) | 八条件标签图 → 0 至 3 阶拉普拉斯滤波 → 32 维修正。冻结后接正弦校正头。 |
| [s/Trees](catalog/early-Trees.md) 🟧 | [Extremely Randomized Trees（2006）](https://link.springer.com/article/10.1007/s10994-006-6226-1) | 与早期 Ridge 相同的 10 维输入 → 48 棵极端随机树。 |
| [s/Uniform](catalog/early-Uniform.md) 项目设计 | 项目设计，与 Router 和 Policy 共用相同候选。 | 四个候选 → 固定等权平均。 |

## 字母相同，含义怎样区分

| 出现位置 | 具体含义 |
| --- | --- |
| [新七项](prs/README.md) | P 配对保留，R 可靠性学习，S 共享与特异效应。组合共同训练新增分支。 |
| [Pool](catalog/group-pool.md) 🟦 🟧 | P 对应 PrecisionShrink，R 对应 PrecisionRidge。取已有预测的等权平均。 |
| [FMPT 等候选](modules.md#单靶预测候选) | P 是双靶减搭档的均值，T 是三靶减互补双靶，S 是全测才有的目标单靶训练效应。 |
| [SumABC](catalog/SumABC.md) 🟧 | A、B、C 分别是 PairGlobal、Sub11、Dual111 的修正量。恢复目标的 A、B、C 则是三种扰动标签。 |
