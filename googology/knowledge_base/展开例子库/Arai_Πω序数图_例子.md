# Arai Πω 反射序数图 例子

## 1. 思路

统一处理所有 $\Pi_n$ 反射 ($n < \omega$)，给出"$\Pi_\omega$ 反射"图记号。

## 2. 关键

- 节点带可变 $\Pi_n$ 模板（$n$ 为参数）；
- 跨 $n$ 的反射通过对 $n$ 的诱导处理；
- 极限给出 $\mathrm{KP} + \forall n\,\Pi_n\text{-Refl}$ 的 PTO。

## 3. 强度

约对应 Stegert 全 $\Pi_n$-反射 OCF。

## 4. 算法

序数比较仍可判定，但树宽度随 $n$ 指数增长。

## 5. 系统 $O_d$ 的统一构造

符号 $\{0,\Omega,\pi,+,\phi,d\}$；分类 $\{\pi\} \cup D^Q \subset R \subset SC \subset P \subset O_d$，其中 $R = \{\pi\} \dot\cup D^Q \dot\cup SR$，$SR = \{\Omega\} \cup \{\kappa^{+k}: \kappa \in D^Q, k>0\}$。

**核心节点**：$\eta = d^q_\sigma\alpha$，$\sigma \in \{\pi\} \cup D^Q$，$q = (j_m,\kappa_m,\tau_m,v_m)_{m\le l}$ 为长度 $l+1$ 的四元组序列，$Q(\eta)=q$，$c(\eta)=\{\alpha\}\cup q$。

**子系统**：
- $O_d(\mu)$：约束 $Q(\rho) = (2,\pi,\sigma,v)$（$v=0,1$），即递归 Mahlo；
- $O_d(\mu^3)$：允许 $d^2_\pi$、$d^1_\sigma$、$d^0_\tau$ 三层迭代，对应递归超 Mahlo。

**算子 $\Gamma_2, \Gamma_M, \Gamma_{hM}, \Gamma_3$**（$\Pi^0_1$ 持续性算子）：分别刻画基础闭包、Mahlo 反射、超 Mahlo 反射、$\Pi_3$ 反射的逐层归纳；定义 $\alpha \in \Gamma_2(X) \Leftrightarrow \alpha<\pi \wedge \alpha \notin R \wedge lpha \in G(X)$，其中 $G(X) = \{lpha : lpha \in C_lpha(X) \wedge C_lpha(X)|lpha \subseteq X\}$；$\Gamma_M$ 在 $\Gamma_2$ 之上叠加 $RM \setminus \{\pi\}$ 闭包。

**比较关系 $\alpha < \beta$**：在 $\alpha,\beta \in D_\sigma$ 同 $b$ 时归约为 $Q(\alpha) <_{lex} Q(\beta)$（按 $q$ 反向字典序）。
