# 改进方法的文献来源

[首页](../README.md) · [上周 31 种方法完整评分表](../README.md#previous-31) · [234 项标记表](catalog/origins.csv) · [六种子排名](../results/exploration/README.md) · [补充实验](../results/exploration/supplement.md) · [强化学习与预训练](#training)

以[上周 31 篇论文清单](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a)为对照，按论文身份核对。同一论文的预印本、会议版和公式链接合并计一次。

| 标记 | 怎样读 | 示例 |
| --- | --- | --- |
| 🟦 上周沿用 | 数字沿用上周论文总表的编号，点击下表可回到当时的方法页 | [CHAT-GNN_INR](catalog/CHAT-GNN_INR.md) 同时借鉴 05 的条件图注意力和 03 的坐标表示 |
| 🟧 本轮新增 | 这套改进引用、但不在上周 31 篇清单中的论文、技术资料或统计依据 | [Tune001](catalog/Tune001.md) 借鉴 OCCAM 的效应监督和非负堆叠回归 |
| 🟦 🟧 两类都有 | 同一配置有两类依据，集成按照实际参加的成员归类 | [Effect_INR](catalog/Effect_INR.md) 使用 03 TabINR 的坐标表示，并借鉴 OCCAM 的效应监督 |
| 项目设计 | 这一步只记录项目内部规则或对照，没有单列外部论文 | [Uniform](catalog/early-Uniform.md) 对四个候选赋相同权重 |

**标记只说明参考来源。** “新增”以这份清单为界，不代表论文近期发表、团队首次阅读或模型首创。具体借用了什么、关闭了什么，以每项的模块开关和实现为准。公共主干 11 只在原版行标出，避免把每一次改动都计作沿用了上周的模块。

## 上周哪些论文进入了这次改进

[上周评分表](../README.md#previous-31)的“周末用途”一栏标出下列十项。第 11 项提供公共主干，其余九项分别启发了不同实验。下表列出每项思路对应的配置。是否提高分数，要看该配置与配对对照的实测差值。

| 原项目编号与方法 | 原论文 | 这次怎么用 | 本项目配置 |
| --- | --- | --- | --- |
| 🟦 [01 ReMasker](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 遮挡部分表达值，先训练网络恢复被遮挡的值，再微调 | [Mask](catalog/early-Mask.md) |
| 🟦 [02 PMAE](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md) | [论文](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 对同批次条件效应做掩码和特征混合，另测加入坐标校正头的版本 | [PMAE](catalog/early-PMAE.md)、[PMAE_INR](catalog/early-PMAE_INR.md) |
| 🟦 [03 TabINR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md) | [论文](https://arxiv.org/abs/2510.01136) | 用训练特征和基因嵌入预测残差，比较有无正弦激活、基因标识和差分特征 | [INR](catalog/INR.md)、[CHAT-GNN_INR](catalog/CHAT-GNN_INR.md) |
| 🟦 [04 Polynormer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 在八个扰动条件组成的图上结合局部乘性注意力和全图线性注意力 | [Polynormer](catalog/early-Polynormer.md)、[Polynormer_INR](catalog/early-Polynormer_INR.md) |
| 🟦 [05 CHAT-GNN](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md) | [论文](https://ieeexplore.ieee.org/document/10884168) | 按通道汇总邻居信息，比较真实连边、重连和仅保留自身的条件图 | [CHAT-GNN](catalog/CHAT-GNN.md)、[CHAT-GNN_Rewired](catalog/CHAT-GNN_Rewired.md)、[CHAT-GNN_Self](catalog/CHAT-GNN_Self.md) |
| 🟦 [06 TaylorNet](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md) | [论文](https://doi.org/10.1016/j.neucom.2024.128358) | 用图拉普拉斯的不同阶数表示条件之间的关系 | [TaylorNet](catalog/early-TaylorNet.md)、[TaylorNet_INR](catalog/early-TaylorNet_INR.md) |
| 🟦 [07 RealMLP](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md) | [论文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 在对照编码前给各基因增加可学习的缩放系数 | [Scale](catalog/early-Scale.md)、[DeepScale](catalog/early-DeepScale.md) |
| 🟦 [08 TabR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | 用训练特征检索相近样本，距离与筛选规则由项目设定 | [Retrieval](catalog/early-Retrieval.md) |
| 🟦 [11 PerturBench LatentAdditive](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md) | [论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | 共同起点。分别编码对照与扰动，将两者相加后解码 | [Base](catalog/Base.md) |
| 🟦 [18 Set Transformer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md) | [论文](https://proceedings.mlr.press/v97/lee19d.html) | 对活跃靶点做自注意力，或让查询靶读取条件集合中的信息 | [GateSet](catalog/early-GateSet.md)、[Set001](catalog/Set001.md) |

## 本轮重点方案怎样组合

| 方案 | 参考来源 | 项目内部的改动 |
| --- | --- | --- |
| [CellFMPT（C）](cts/README.md#cellfmpt) | 🟧 [PCA 综述](https://pubmed.ncbi.nlm.nih.gov/26953178/)、[非负堆叠回归](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 在组内变异的主要方向和其余方向分别校准预测权重 |
| [Tune001（T）](cts/README.md#tune001) | 🟧 [OCCAM](https://arxiv.org/html/2611.21959v1)、[非负堆叠回归](https://statistics.berkeley.edu/sites/default/files/tech-reports/367.pdf) | 对条件均值做监督微调，再用验证集校准候选预测 |
| [SumABC](SumABC.md) | 🟧 [PCA 综述](https://pubmed.ncbi.nlm.nih.gov/26953178/)、[LoRA](https://arxiv.org/abs/2106.09685) 的低维映射思路 | 分别计算 [PairGlobal](catalog/PairGlobal.md)、[Sub11](catalog/Sub11.md)、[Dual111](catalog/Dual111.md) 的修正量，给原版加回一次 |
| [配对保留（P）](prs/README.md#p-配对保留) | 项目设计，承接 [Diff01](catalog/Diff01.md) | 将每条实测差分与原搭档配对，分路线学习修正系数 |
| [可靠性学习（R）](prs/README.md#r-可靠性学习) | 🟧 [方差收缩](https://pubmed.ncbi.nlm.nih.gov/16646809/)、[局部专家混合](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf)，经 [EqualShrink](catalog/EqualShrink.md)、[Gate1010](catalog/Gate1010.md) 间接启发 | 用训练中可见的单靶判断差分何时比主干更准 |
| [共享与特异分支（S）](cts/README.md#shared) | 🟧 [LoRA](https://arxiv.org/abs/2106.09685) 仅间接启发了早期低维映射，直接前身是 [Dual111](catalog/Dual111.md) | 将同批共同偏移与靶点特异修正分开，在三个单靶模型输出上中心化 |

[PR、PS、RS、PRS](prs/README.md#七种配置怎样训练) 和 [CT、CS、TS、CTS](cts/results.md#design) 的来源随实际开启的分支确定。**CT 的 C 和 T 分别代表 CellFMPT 和 Tune001。这两项没有启用图网络、Policy 或 Mask。** SumABC 的字母表示另一组修正量。

<a id="training"></a>

## 强化学习与预训练

两项都做过。以下分数取自[单种子逐方向记录](../results/exploration/single-seed.csv)，使用同一个主实验种子 1905。每个设置先对四组三靶各自的三个方向等权平均，再对四组等权平均。最后一列用未取整的四项均分减去同种子原版的均分。

| 方法与来源 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 平均 ATE-Pearson ↑ | 相对原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [🟦 11 原版](catalog/Base.md) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [🟧 监督路由 Router](catalog/early-Router.md) | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [🟧 单步强化学习 Policy](catalog/early-Policy.md) | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [🟦 01 掩码预训练 Mask](catalog/early-Mask.md) | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |

**🟧 Policy 用奖励来训练选择器。** 借鉴 [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)，每次从四个候选中抽取一个，奖励为相对主干的平方误差降幅，预测时按概率加权。监督式 [Router](catalog/early-Router.md) 则直接利用四个候选的误差。Policy 相对原版为 **+0.001453**，相对 Router 为 **−0.000022**。单种子结果不能说明策略梯度优于监督训练。[策略损失代码](implementation/early-ten-heads.md)

**🟦 Mask 先去噪，再微调。** 沿用第 01 篇 ReMasker 的遮挡思路。以 20% 概率遮挡训练表达值，只对被遮挡位置算误差，预训练 10 轮后进入常规微调。预训练阶段单独固定随机种子 3905。相对同种子原版，GSE90063 两项均下降，GSE211862 两项均上升，四项平均变化 **−0.000128**。[去噪网络代码](implementation/early-ten-model.md)

**容易混淆的三处。** [PMAE](catalog/early-PMAE.md) 在条件效应上使用掩码分支。[Tune001](catalog/Tune001.md) 从已有主干开始监督微调。这两项都没有执行 Mask 的十轮去噪预训练。[Dueling Network](https://proceedings.mlr.press/v48/wangf16.pdf#page=5) 是 S 设计完成后查到的结构相关工作。S 训练时没有动作采样或奖励信号。

<details>
<summary>核验训练方式 · 查看归档脚本中的策略梯度和掩码损失</summary>

下方为已核对原文件摘要的局部代码，保留上下文依赖。每种配置对应 48 个方向与设置的组合。Mask 的 48 份预训练记录均有 10 轮，未将预训练种子算作第二次独立实验。

[heads.py · 原文件第 103–112 行](implementation/early-ten-heads.md)

```python
            elif name=='Router':
                # Full-information expected squared loss, identical actions to Policy.
                loss=(prob*(act-yy[:,None]).square()).sum(-1).mean()/scale**2
            elif name=='Policy':
                # Single-step contextual bandit, observed scalar reward for a sampled action.
                pick=torch.multinomial(prob.detach(),1,generator=g)
                value=act.gather(1,pick).flatten()
                reward=((act[:,0]-yy).square()-(value-yy).square())/scale**2
                logp=prob.gather(1,pick).flatten().clamp_min(1e-20).log()
                loss=-(reward.detach()*logp).mean()
```

[fit.py · 原文件第 34–50 行](implementation/early-ten-fit.md)

```python
    if method=='Mask':
        opt=torch.optim.Adam(net.parameters(),lr=3e-4,weight_decay=1e-8,fused=True)
        rg=np.random.default_rng(3905);torch.manual_seed(3905)
        fixed=torch.rand_like(vy)<.20
        with (dest/'pre.csv').open('w',encoding='utf8',newline='') as handle:
            writer=csv.writer(handle);writer.writerow(['epoch','train_mse','val_mse','objective'])
            for pre in range(1,11):
                net.train();total=torch.zeros((),device='cuda');num=torch.zeros((),device='cuda')
                for ii in np.array_split(rg.permutation(n),math.ceil(n/128)):
                    ix=tensor(ii)
                    original=yt[ix]
                    mask=torch.rand_like(original)<.20
                    err=(net.denoise(original,bct[ix],mask)-original).square()*mask
                    opt.zero_grad(set_to_none=True)
                    loss=err.sum()/mask.sum()
                    loss.backward();opt.step()
                    total+=err.detach().sum();num+=mask.sum()
```

</details>

## 全部历史配置

[逐项标记表（CSV）](catalog/origins.csv)覆盖 [192 项六种子配置](../results/exploration/README.md) 和 [42 项补充实验](../results/exploration/supplement.md)。下表按配置计数，一篇论文可用于多个配置。后续 P、R、S 和 C、T、S 的组合在上方单列。

| 分类 | 配置数 |
| --- | ---: |
| 🟦 仅上周沿用，含原版 | 30 |
| 🟧 仅本轮新增依据 | 133 |
| 🟦 🟧 两类都有 | 56 |
| 项目设计，未另列外部依据 | 15 |
| **合计** | **234** |

归类取自[逐项来源与开关](catalog/configurations.csv)和[各类改动的文献说明](provenance.md)。岭惩罚仅计入明确启用它的回归配置。Pool 按[五个候选的开关](modules.md#pool-的五个候选)合并参考来源。各类别显示其成员涉及的来源，查看具体配置时以该行链接为准。
