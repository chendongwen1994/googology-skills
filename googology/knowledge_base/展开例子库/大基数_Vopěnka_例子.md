# 大基数 — Vopěnka 例子

## 1. Vopěnka 原理 (VP)

任何真类 $\mathcal{C}$ 的同型结构组中存在两个不同结构 $A, B \in \mathcal{C}$，满足 $\exists$ 初等嵌入 $j: A \to B$。

## 2. 等价

- 对每个 $n$，存在 $C^{(n)}$-可扩展基数；
- 存在真类 Woodin / 真类超紧致 + 反射条件。

## 3. 强度

Vopěnka $\gg$ "存在真类超紧致" $\gg$ 单一可扩展。

## 4. 数学应用

- 范畴论中 Lurie 的可表示性定理；
- "局部可表示范畴"在 VP 下良好；
- 同伦论中"小对象论证"的强化版。

## 5. 一致性

VP 兼容 ZFC（在大基数公理意义下），但远强于多数日常使用的公理。

## 6. 精细形式（PDF §17.9, 书页 683–684）

- **局部 Vopěnka**（定义 17.47）：称 $X$ 在 $\kappa$ 中是 Vopěnka 的，当且仅当对任何序列 $\langle M_\alpha \mid \alpha<\kappa\rangle$，存在 $j: M_\alpha \prec M_\beta$ ($\alpha<\beta<\kappa$) 其临界点低于 $X$。$\kappa$ 是 Vopěnka $:\Leftrightarrow$ $\kappa$ 在 $\kappa$ 中是 Vopěnka 的。
- **Vopěnka 滤子**（定理 17.72）：$F=\{X\subseteq\kappa \mid \kappa-X \text{ 不是 } \kappa \text{ 中的 Vopěnka}\}$；$F$ 恰当 $\Leftrightarrow V_\kappa\models$ Vopěnka 原理 $\Leftrightarrow \kappa$ 是 Vopěnka 的。
- 定理 17.73：Vopěnka 原理 $\Rightarrow$ 存在可扩展基数。
- 定理 17.74（不可达 $\kappa$ 的等价刻画）：(1) $\kappa$ Vopěnka；(2) $\forall A\subseteq V_\kappa, \forall \eta<\kappa$，$\exists\alpha<\kappa$ 在 $A$ 中是 $\eta$-可扩展（定义 17.48）；(3) 类似地 $\eta$-超紧。
- 定理 17.80(b)：若 $\kappa$ 几乎巨大，则 $\kappa$ 上有正规超滤 $U$ 使 $\{\alpha<\kappa: \alpha \text{ Vopěnka}\}\in U$。

（$C^{(n)}$ 层级的统一表达原 PDF 未明确给出，详见 Bagaria 关于 $C^{(n)}$-extendible 的工作。）

