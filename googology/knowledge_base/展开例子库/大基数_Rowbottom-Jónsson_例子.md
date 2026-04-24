# 大基数 — Rowbottom / Jónsson 例子

## 1. Jónsson 基数

$\kappa$ **Jónsson** $:\Leftrightarrow$ 任何 $f: [\kappa]^{<\omega} \to \kappa$ 有真子集 $X \subset \kappa$，$|X| = \kappa$，$f''[X]^{<\omega} \neq \kappa$（即 $X$ 在 $f$ 下不全射）。

直觉："$\kappa$ 不能被有限元函数完全'见'"。

## 2. Rowbottom 基数

$\kappa$ **Rowbottom** $:\Leftrightarrow$ $\kappa \to [\kappa]^{<\omega}_{\lambda, <\omega}$ 对所有 $\lambda < \kappa$。

## 3. 强度

- Ramsey $\Rightarrow$ Rowbottom $\Rightarrow$ Jónsson；
- Jónsson 兼容 $V = L$？开放（与 0# 关联）；
- Rowbottom 与 0# 不相容。

## 4. 应用

Jónsson 基数排除了"$\kappa$ 上的 Jónsson 代数"，是模型论中重要不变量。

## 5. 等价刻画与划分性质

**精确划分性质**（PDF §17.5）：定义
$$eta 	o [lpha]^\gamma_{\delta, <\eta} :\Leftrightarrow orall f: [eta]^\gamma 	o \delta,\ \exists H \in [eta]^lpha,\ |f''[H]^\gamma| < \eta.$$

- **$
u$-Rowbottom**（定义17.18）：对任意 $\lambda < \kappa$，$\kappa 	o [\kappa]^{<\omega}_{\lambda, <
u}$；$\kappa$ 是 Rowbottom $\Leftrightarrow$ $\kappa$ 是 $\omega_1$-Rowbottom。
- **Jónsson**（定义17.19）：$\kappa 	o [\kappa]^{<\omega}_\kappa$。

**模型论等价**（PDF §17.8 定理17.47, 定义17.38-17.39）：通过将划分性质 $(\kappa,\lambda) 	o (\mu, <
u)$ 与 $\kappa 	o [\mu]^{<\omega}_{\lambda, <
u}$ 关联：
- $\kappa > leph_1$ 是 Rowbottom $\Leftrightarrow$ 对任意不可数 $\lambda < \kappa$，$(\kappa,\lambda) 	o (\kappa, leph_0)$；
- $\kappa$ 是 Jónsson $\Leftrightarrow$ 每个大小为 $\kappa$ 的模型有大小为 $\kappa$ 的真初等子模型。

**强度关系**：每个 Rowbottom 都是 Jónsson；每个 Ramsey 都是 Rowbottom（PDF §17.5 末段）。Rowbottom 与 Jónsson 的一致性强度相同（PDF §17.8）。Rowbottom 与 covering lemma 的精细关联详见 PDF §17.7 及 Jech / Kanamori 的内模型理论文献。

