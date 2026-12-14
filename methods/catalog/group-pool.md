# 预测等权集成 · 26 项

🟦 **上周沿用**（编号对应上周 31 篇）　🟧 **本轮新增**（该清单外的依据）　双标表示两类都有。公共主干只在原版标一次。[来源对照表](../origins.md) · [强化学习与预训练](../origins.md#training)

[全部配置](README.md) · [模块关系表](../modules.md) · [指标定义](../../results/formulas.md)

先平均多个分支的预测向量，再计算指标。 主表 · 6 个种子。点配置名查看模块来源、改动、公式、损失和配对分差。

五个开关从左到右依次为 [G](CHAT-GNN_INR.md)、[E](Effect_INR.md)、[P](PrecisionShrink.md)、[R](PrecisionRidge.md)、[N](Gate1111.md)。这里给出同时启用至少两项的全部 26 种组合。

| 配置 | 实际模块与开关 | 对应比较 |
| --- | --- | --- |
| [Pool11100](Pool11100.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionShrink → 各占 1/3 | [Pool11000](Pool11000.md) |
| [Pool11110](Pool11110.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionShrink ＋ PrecisionRidge → 各占 1/4 | [Pool11100](Pool11100.md) |
| [Pool11101](Pool11101.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionShrink ＋ Gate1111 → 各占 1/4 | [Pool11100](Pool11100.md) |
| [Pool10100](Pool10100.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionShrink → 各占 1/2 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [Pool01100](Pool01100.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionShrink → 各占 1/2 | [Effect_INR](Effect_INR.md) |
| [Pool11111](Pool11111.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionShrink ＋ PrecisionRidge ＋ Gate1111 → 各占 1/5 | [Pool11110](Pool11110.md) |
| [Pool11010](Pool11010.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionRidge → 各占 1/3 | [Pool11000](Pool11000.md) |
| [Pool10110](Pool10110.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionShrink ＋ PrecisionRidge → 各占 1/3 | [Pool10100](Pool10100.md) |
| [Pool11001](Pool11001.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ Gate1111 → 各占 1/3 | [Pool11000](Pool11000.md) |
| [Pool01110](Pool01110.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionShrink ＋ PrecisionRidge → 各占 1/3 | [Pool01100](Pool01100.md) |
| [Pool10101](Pool10101.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionShrink ＋ Gate1111 → 各占 1/3 | [Pool10100](Pool10100.md) |
| [Pool01101](Pool01101.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionShrink ＋ Gate1111 → 各占 1/3 | [Pool01100](Pool01100.md) |
| [Pool11011](Pool11011.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR ＋ PrecisionRidge ＋ Gate1111 → 各占 1/4 | [Pool11010](Pool11010.md) |
| [Pool10111](Pool10111.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionShrink ＋ PrecisionRidge ＋ Gate1111 → 各占 1/4 | [Pool10110](Pool10110.md) |
| [Pool11000](Pool11000.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Effect_INR → 各占 1/2 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [Pool01111](Pool01111.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionShrink ＋ PrecisionRidge ＋ Gate1111 → 各占 1/4 | [Pool01110](Pool01110.md) |
| [Pool10010](Pool10010.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionRidge → 各占 1/2 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [Pool01010](Pool01010.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionRidge → 各占 1/2 | [Effect_INR](Effect_INR.md) |
| [Pool10001](Pool10001.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ Gate1111 → 各占 1/2 | [CHAT-GNN_INR](CHAT-GNN_INR.md) |
| [Pool01001](Pool01001.md) 🟦 03 🟧 | Effect_INR ＋ Gate1111 → 各占 1/2 | [Effect_INR](Effect_INR.md) |
| [Pool10011](Pool10011.md) 🟦 03、05 🟧 | CHAT-GNN_INR ＋ PrecisionRidge ＋ Gate1111 → 各占 1/3 | [Pool10010](Pool10010.md) |
| [Pool01011](Pool01011.md) 🟦 03 🟧 | Effect_INR ＋ PrecisionRidge ＋ Gate1111 → 各占 1/3 | [Pool01010](Pool01010.md) |
| [Pool00110](Pool00110.md) 🟧 | PrecisionShrink ＋ PrecisionRidge → 各占 1/2 | [PrecisionShrink](PrecisionShrink.md) |
| [Pool00101](Pool00101.md) 🟧 | PrecisionShrink ＋ Gate1111 → 各占 1/2 | [PrecisionShrink](PrecisionShrink.md) |
| [Pool00111](Pool00111.md) 🟧 | PrecisionShrink ＋ PrecisionRidge ＋ Gate1111 → 各占 1/3 | [Pool00110](Pool00110.md) |
| [Pool00011](Pool00011.md) 🟧 | PrecisionRidge ＋ Gate1111 → 各占 1/2 | [PrecisionRidge](PrecisionRidge.md) |

## 平均 ATE-Pearson ↑

按四项等权均分从高到低排列。差值使用相同种子的原版。

| 配置 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | Δ 原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pool11100](Pool11100.md) 🟦 03、05 🟧 | 0.697301 | 0.652883 | 0.652507 | 0.810679 | 0.703342 | +0.015222 |
| [Pool11110](Pool11110.md) 🟦 03、05 🟧 | 0.694915 | 0.652848 | 0.653005 | 0.811243 | 0.703003 | +0.014882 |
| [Pool11101](Pool11101.md) 🟦 03、05 🟧 | 0.695404 | 0.653050 | 0.653097 | 0.809977 | 0.702882 | +0.014761 |
| [Pool10100](Pool10100.md) 🟦 03、05 🟧 | 0.698144 | 0.653033 | 0.649933 | 0.810091 | 0.702801 | +0.014680 |
| [Pool01100](Pool01100.md) 🟦 03 🟧 | 0.692610 | 0.653499 | 0.652891 | 0.810968 | 0.702492 | +0.014372 |
| [Pool11111](Pool11111.md) 🟦 03、05 🟧 | 0.693244 | 0.652293 | 0.653007 | 0.810493 | 0.702259 | +0.014139 |
| [Pool11010](Pool11010.md) 🟦 03、05 🟧 | 0.694161 | 0.651365 | 0.652659 | 0.810833 | 0.702254 | +0.014134 |
| [Pool10110](Pool10110.md) 🟦 03、05 🟧 | 0.693938 | 0.652230 | 0.651484 | 0.810899 | 0.702138 | +0.014017 |
| [Pool11001](Pool11001.md) 🟦 03、05 🟧 | 0.694745 | 0.651612 | 0.652821 | 0.809060 | 0.702060 | +0.013939 |
| [Pool01110](Pool01110.md) 🟦 03 🟧 | 0.690582 | 0.652781 | 0.652816 | 0.811545 | 0.701931 | +0.013811 |
| [Pool10101](Pool10101.md) 🟦 03、05 🟧 | 0.694690 | 0.652317 | 0.651507 | 0.809056 | 0.701893 | +0.013772 |
| [Pool01101](Pool01101.md) 🟦 03 🟧 | 0.691187 | 0.652856 | 0.652918 | 0.809850 | 0.701703 | +0.013582 |
| [Pool11011](Pool11011.md) 🟦 03、05 🟧 | 0.692624 | 0.651102 | 0.653017 | 0.810052 | 0.701699 | +0.013578 |
| [Pool10111](Pool10111.md) 🟦 03、05 🟧 | 0.691664 | 0.651095 | 0.651699 | 0.809884 | 0.701086 | +0.012965 |
| [Pool11000](Pool11000.md) 🟦 03、05 🟧 | 0.694915 | 0.649548 | 0.650329 | 0.809296 | 0.701022 | +0.012902 |
| [Pool01111](Pool01111.md) 🟦 03 🟧 | 0.689225 | 0.651592 | 0.652501 | 0.810474 | 0.700948 | +0.012827 |
| [Pool10010](Pool10010.md) 🟦 03、05 🟧 | 0.692842 | 0.649855 | 0.650208 | 0.810226 | 0.700782 | +0.012662 |
| [Pool01010](Pool01010.md) 🟦 03 🟧 | 0.687663 | 0.650663 | 0.652821 | 0.811208 | 0.700588 | +0.012468 |
| [Pool10001](Pool10001.md) 🟦 03、05 🟧 | 0.693905 | 0.649801 | 0.650303 | 0.807156 | 0.700291 | +0.012171 |
| [Pool01001](Pool01001.md) 🟦 03 🟧 | 0.688395 | 0.650582 | 0.653029 | 0.808492 | 0.700124 | +0.012004 |
| [Pool10011](Pool10011.md) 🟦 03、05 🟧 | 0.690512 | 0.648934 | 0.651323 | 0.809095 | 0.699966 | +0.011846 |
| [Pool01011](Pool01011.md) 🟦 03 🟧 | 0.687203 | 0.649626 | 0.652582 | 0.809936 | 0.699837 | +0.011716 |
| [Pool00110](Pool00110.md) 🟧 | 0.686740 | 0.650903 | 0.650401 | 0.811104 | 0.699787 | +0.011666 |
| [Pool00101](Pool00101.md) 🟧 | 0.687828 | 0.650446 | 0.650324 | 0.808177 | 0.699194 | +0.011073 |
| [Pool00111](Pool00111.md) 🟧 | 0.685359 | 0.648847 | 0.650333 | 0.809514 | 0.698513 | +0.010393 |
| [Pool00011](Pool00011.md) 🟧 | 0.680606 | 0.643330 | 0.649471 | 0.808163 | 0.695392 | +0.007272 |
