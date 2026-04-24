# Takeuti 序数图 例子

## 1. 思路

1950s Takeuti 用"图节点"替代序数项，给出 $\Pi^1_1\text{-CA}$ 一致性记号。

## 2. 关键

- 节点 = (深度, 反射类型) 配对；
- 边 = 子序数关系；
- 可数树编码代替 $\theta$ / $\psi$ 项。

## 3. 强度

PTO($\Pi^1_1\text{-CA}_0$)，与 Buchholz $\psi_{\Omega_1}(\Omega_\omega)$ 等价。

## 4. 历史地位

- 早于 Bachmann ψ；
- 启发 Arai 的"反射序数图"系列；
- 较 OCF 更接近图论 / 自动机思维。

## 5. 形式构造

给定良序集 $I$（最小元 $0$）与 $A$，序数图集合按以下递归构造：
- $0$ 是序数图（连通的）；
- 若 $i \in I$，$a \in A$，$\alpha$ 为序数图，则 $(i,a,\alpha)$ 是连通的序数图；
- 若 $\alpha_1,\dots,\alpha_n$（$n>1$）连通，则 $\alpha_1+\cdots+\alpha_n$ 是非连通的序数图。

**等价关系**：$0=0$；$\alpha=\beta \Rightarrow (i,a,\alpha)=(i,a,\beta)$；和的项可任意置换。

**$j$-活跃 / $j$-节**：若 $\beta$ 出现于 $\gamma$、$\gamma$ 出现于 $\alpha$ 中，且所有连接 $\beta$ 的 $i \in I$ 至少为 $j$，则 $\beta$ 在 $\alpha$ 中 $j$-活跃；$(i,a,\gamma)$ $j$-活跃则 $\gamma$ 是 $\alpha$ 的 $j$-节。

**比较 $<_{\tilde\imath}$**（$\tilde\imath \in \bar I = I \cup \{\infty\}$）：分非零、和、连通、$\infty$ 四类递归判定（PDF §16.20 定义 16.47），其极限可达 BO（大可数序数）。
