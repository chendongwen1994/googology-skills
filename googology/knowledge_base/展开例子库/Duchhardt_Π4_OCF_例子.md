# Duchhardt Π4 OCF 例子

## 1. 目标

把 Rathjen 弱紧致 OCF 推广到 $\Pi_4$-反射。

## 2. 关键

引入"反射模板 (reflection template)"：
- 每个模板编码一族 $\Pi_n$ 反射模式；
- $\Pi_4$ 模板比 $\Pi_3$ 多一层量词嵌套。

## 3. 折叠函数

$\Psi^\alpha_X$，其中 $X$ 是反射模板，$\alpha$ 是层级。

$$\Psi^\alpha_X(\pi) := \min\{\beta < \pi : C(\alpha, \beta) \cap \pi \subseteq \beta, X \text{ 在 } \beta \text{ 处反射}\}$$

## 4. 强度

PTO(KP + Π4-Refl)。中间过渡到 Stegert 的全 $\Pi_n$ 框架。

## 5. Π4 模板的元层级递归条件（基于 PDF §16.17 Duchhardt 的 Π4 OCF，定义 16.36）

### 5.1 三类折叠函数（PDF 公式 16.212–16.214）

PDF §16.17 给出 $C(\alpha,\beta)$ 在 $+, \varphi, p$ 与下列折叠下封闭：

$$(\alpha_0,\gamma) \mapsto \Psi^K_{\alpha_0}[\gamma],\quad \text{若 } \alpha_0 < \alpha \text{ 且 } \gamma < K$$

$$(\kappa,\alpha_0,\xi,\gamma) \mapsto \Psi^\kappa_{\alpha_0,\xi}[\gamma],\quad \text{若 } \xi < \alpha_0 < \alpha,\ \gamma<\kappa,\ \kappa\in\Pi^1_1[A^K_\xi]$$

$$(\pi,\kappa,\alpha_0,\alpha_1,\xi,\gamma) \mapsto \Psi^{\pi,\xi}_{\alpha_0,\alpha_1,\xi}[\gamma],\quad \text{若 } \xi,\alpha_1 < \alpha_0 < \alpha,\ \gamma<\pi,\ \kappa\in\Pi^1_1[A^K_\xi]\ \land\ A^\kappa_{\alpha_1}\cap A^K_\xi \text{ 在 } \pi \text{ 中平稳}$$

### 5.2 反射类 $A^K_\alpha$ 的元层级递推（PDF 公式 16.216–16.221）

- **底层**：$A^K_0 = \mathrm{SC} \cap K$，$A^K_1 = \mathrm{Reg} \cap K$；
- **递推**（$\alpha > 1$）：

$$A^K_\alpha = \{\kappa < K \mid \alpha \in C(\alpha,\kappa) \land (\forall \alpha_0 <^C_\kappa \alpha)(\kappa \in \Pi^1_1[A^K_{\alpha_0}])\}$$

- **$A^\kappa_\alpha$（PDF 16.220–16.221）** 嵌套要求 $\alpha,\kappa \in C(\alpha,\pi)$，并对 $\forall\alpha_0,\xi <^C_\pi \alpha$ 满足 $\kappa\in\Pi^1_1[A^K_\xi]\land A^\kappa_{\alpha_0}\cap A^K_\xi$ 在 $\pi$ 中平稳，且对所有 $\kappa' \in C(\alpha,\pi),\ \kappa'\geq\kappa$，平稳性在 $\kappa,\pi$ 间双向传递（含 $\to^*$ 反向：以 $<_L$-最小见证 club 反推）；
- **元层级良基**：$\alpha \in C^4(\alpha, K)$ 且 $\alpha < \varepsilon_{K+1}$；超出此范围 $A^K_\alpha$ 退化；
- **折叠值**：$\Psi^K_\alpha[\gamma] \simeq \mu A^K_\alpha[\gamma]$；
- **PTO**：$\psi_\Omega\bigl(\Psi^K_{\varepsilon_{K+1}}[0]\bigr) = \mathrm{PTO}(\mathrm{KP}+\Pi_4\text{-Refl})$。

Duchhardt 引入 $\Pi_4$-反射模板族 $\{T^4_n\}$，其元层级递归条件：
- **底层 $T^4_0$**：取 $K^4=$ 第一个 $\Pi^1_4$-不可描述基数；
- **递推**：$T^4_{n+1}(\alpha)=$ 在 $T^4_n$-不动点类中第 $\alpha$ 个 $\Pi_4$-反射点；
- **元层级良基条件**：要求 $\alpha\in C^4(\alpha,K^4)$ 且 $\alpha<\varepsilon_{K^4+1}$；超出此范围 $T^4$ 退化为 $\Pi_3$ 模板；
- **折叠**：$\Psi^4_\pi$ 在每个反射点 $\pi$ 上对 $\Pi_3$-公式做坍缩，递归依赖 $T^4_n$ 提供的"参数可达性"；
- **PTO**：$\psi_\Omega(T^4_{\varepsilon_{K^4+1}}(0))=\mathrm{PTO}(\mathrm{KP}+\Pi_4\text{-Refl})$。
