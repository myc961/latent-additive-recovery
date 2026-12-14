# 图分支消融 · 14 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

改变校正头的激活、差分特征或基因标识。 补充 · 3 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [CHAT-GNN_SiLU](CHAT-GNN_SiLU.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 十特征投影 + 6 维基因嵌入 → SiLU 校正头。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_SiLU_NoContrast](CHAT-GNN_SiLU_NoContrast.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 屏蔽六个输入 → 拼接基因嵌入 → SiLU 残差。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_INR_NoContrast](CHAT-GNN_INR_NoContrast.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 屏蔽六项后接正弦校正头。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Effect_SiLU](CHAT-GNN_Effect_SiLU.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 十特征投影 + 6 维基因嵌入 → SiLU 校正头。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Effect_INR_NoContrast](CHAT-GNN_Effect_INR_NoContrast.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 屏蔽六项后接正弦校正头。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Effect_SiLU_NoContrast](CHAT-GNN_Effect_SiLU_NoContrast.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 屏蔽六个输入 → 拼接基因嵌入 → SiLU 残差。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Perm2](CHAT-GNN_Perm2.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 保留正弦校正和嵌入容量，按靶点重映射基因索引。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Perm1](CHAT-GNN_Perm1.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 保留正弦校正和嵌入容量，按靶点重映射基因索引。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_INR_NoGene](CHAT-GNN_INR_NoGene.md) 🟦 03、05 | 八节点条件图逐通道注意力 → 十特征正弦校正，关闭基因嵌入。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Effect_Perm1](CHAT-GNN_Effect_Perm1.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 保留正弦校正和嵌入容量，按靶点重映射基因索引。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Effect_Perm2](CHAT-GNN_Effect_Perm2.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 保留正弦校正和嵌入容量，按靶点重映射基因索引。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Effect_INR_NoGene](CHAT-GNN_Effect_INR_NoGene.md) 🟦 03、05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 十特征正弦校正，关闭基因嵌入。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |
| [CHAT-GNN_Ridge](CHAT-GNN_Ridge.md) 🟦 05 🟧 | 八节点条件图逐通道注意力 → 十特征线性校正，无基因嵌入。 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [CHAT-GNN_Effect_Ridge](CHAT-GNN_Effect_Ridge.md) 🟦 05 🟧 | 八节点条件图逐通道注意力 + 0.2 倍非对照组均值损失 → 十特征线性校正，无基因嵌入。 | [CHAT-GNN_Effect_INR](CHAT-GNN_Effect_INR.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [CHAT-GNN_SiLU](CHAT-GNN_SiLU.md) 🟦 03、05 | 0.695431 | 0.648721 | 0.644442 | 0.806727 | 0.698830 | +0.010374 |
| [CHAT-GNN_SiLU_NoContrast](CHAT-GNN_SiLU_NoContrast.md) 🟦 03、05 | 0.695946 | 0.648707 | 0.642786 | 0.806497 | 0.698484 | +0.010027 |
| [CHAT-GNN_INR_NoContrast](CHAT-GNN_INR_NoContrast.md) 🟦 03、05 | 0.696333 | 0.648081 | 0.642762 | 0.806683 | 0.698465 | +0.010008 |
| [CHAT-GNN_Effect_SiLU](CHAT-GNN_Effect_SiLU.md) 🟦 03、05 🟧 | 0.688511 | 0.647382 | 0.644662 | 0.808170 | 0.697181 | +0.008724 |
| [CHAT-GNN_Effect_INR_NoContrast](CHAT-GNN_Effect_INR_NoContrast.md) 🟦 03、05 🟧 | 0.688919 | 0.647829 | 0.643259 | 0.808088 | 0.697024 | +0.008567 |
| [CHAT-GNN_Effect_SiLU_NoContrast](CHAT-GNN_Effect_SiLU_NoContrast.md) 🟦 03、05 🟧 | 0.688702 | 0.647722 | 0.643214 | 0.808122 | 0.696940 | +0.008483 |
| [CHAT-GNN_Perm2](CHAT-GNN_Perm2.md) 🟦 03、05 | 0.686220 | 0.629852 | 0.642887 | 0.806056 | 0.691254 | +0.002797 |
| [CHAT-GNN_Perm1](CHAT-GNN_Perm1.md) 🟦 03、05 | 0.685660 | 0.629267 | 0.643197 | 0.806462 | 0.691146 | +0.002689 |
| [CHAT-GNN_INR_NoGene](CHAT-GNN_INR_NoGene.md) 🟦 03、05 | 0.687181 | 0.627628 | 0.638614 | 0.805731 | 0.689788 | +0.001331 |
| [CHAT-GNN_Effect_Perm1](CHAT-GNN_Effect_Perm1.md) 🟦 03、05 🟧 | 0.677834 | 0.627076 | 0.643530 | 0.807750 | 0.689048 | +0.000591 |
| [CHAT-GNN_Effect_Perm2](CHAT-GNN_Effect_Perm2.md) 🟦 03、05 🟧 | 0.678310 | 0.627130 | 0.642728 | 0.807671 | 0.688960 | +0.000503 |
| [CHAT-GNN_Effect_INR_NoGene](CHAT-GNN_Effect_INR_NoGene.md) 🟦 03、05 🟧 | 0.680682 | 0.624866 | 0.641080 | 0.807577 | 0.688551 | +0.000094 |
| [CHAT-GNN_Ridge](CHAT-GNN_Ridge.md) 🟦 05 🟧 | 0.669830 | 0.623141 | 0.622068 | 0.805052 | 0.680023 | −0.008434 |
| [CHAT-GNN_Effect_Ridge](CHAT-GNN_Effect_Ridge.md) 🟦 05 🟧 | 0.658649 | 0.620750 | 0.627421 | 0.807369 | 0.678547 | −0.009910 |
