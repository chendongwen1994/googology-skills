# Stegert ψ 例子

## 1. 三大概念

- **投影实例 (projection instance)** $X$：形如 $(\pi; \rho-P_n; \lambda-P_0; X'; \beta)$ 等的元组，编码反射条件；
- **反射实例 (reflection instance)** $(X, \xi, \eta, \ldots)$：投影实例 + 反射参数；
- **反射模式 (reflection pattern)**：参数化的实例族 $\rho \mapsto A(\rho)$，定义域典型为 $[\Xi, I)$ 或 $(0, \omega)$。

## 2. 主算子

- $\Psi^\alpha_X(\pi)$：在层级 $\alpha$、实例 $X$ 下对 $\pi$ 的折叠值；
- $M^\alpha_X := \{\langle \kappa, \rho\rangle : \exists \vec{D}\,\langle \kappa, \rho, \vec{D}\rangle \in \mathfrak{X}^\alpha_X\}$：$X$ 的"Mahlo 集"，记录所有满足 $\Pi^1_n$-反射 + $C(\alpha, \kappa)$ 闭性的对；
- $\mathfrak{R}^\alpha$：第 $\alpha$ 层反射类。

## 3. 关键定义

$\mathfrak{X}^\alpha_X$ 由所有 $\langle \kappa, \sigma, \vec{D}\rangle$ 组成，满足：
1. $C(\alpha, \kappa) \cap \pi = \kappa$ 且 $X, \alpha \in C(\alpha, \kappa)$；
2. $\langle V_{\kappa,\sigma}; \in; \vec{D}\rangle \equiv_{\Pi^1_m} \langle V_{\pi,\rho}; \in; C(\alpha,\rho)\rangle$，$\vec{D}$ 取 $<_L$-最小；
3. 对任意 $\xi \in C(\xi,\kappa) \cap [\beta, \alpha)$，$\kappa$ 在 $M^\xi_X$ 中是 $\sigma - \Pi^1_{m-1}$-可约的。

## 4. 实例类型

- 类型 1.x：基本投影实例；
- 类型 2: $\Pi^1_0$-反射；
- 类型 3-13: 多变体（$\bar{\rho}$ 后继 / 极限 / $=\bar\kappa$、有限函数 vs 常值反射模式）；
- 类型 14: 顶层"统一收口"。

## 5. 强度

可达 $\Pi_n$-不可描述、subtle、shrewd 等大基数对应 PTO，覆盖 KP+ 全部 $\Pi_n$-反射。

## 6. Mostowski 坍缩 j_0 的递归参数（基于 PDF §16.18 Stegert 的反射 OCF，定义 16.37）

### 6.1 $C(\alpha,\pi)$ 闭包构造（PDF 公式 16.226–16.228）

设 $\Xi$ 为 $\Pi^2_0$-不可描述基数。同时递归定义：

$$C_0(\alpha,\pi) := \pi \cup \{0,\Xi\}$$

$$C_{n+1}(\alpha,\pi) := C_n(\alpha,\pi) \cup \{\gamma+\omega^\delta\}^\dagger \cup \{\varphi(\xi,\eta)\} \cup \{\kappa^+ : \kappa\in C_n\cap\mathrm{Card}\cap\Xi\} \cup \{\Psi^\gamma_X : X,\gamma\in C_n,\ \gamma<\alpha,\ \Psi^\gamma_X \text{ 良定义}\}$$

$$C(\alpha,\pi) := \bigcup_{n<\omega} C_n(\alpha,\pi)$$

### 6.2 反射配置 $A$（PDF 公式 16.229，子句 0.1）

$\mathrm{dom}(A) = (0,\omega)$，且

$$A(m) = (\Xi, P_m;\ \epsilon;\ \epsilon;\ \omega) \quad\to\ \text{类型 1}$$

技术上 $\vec R_\Xi := \epsilon$。

### 6.3 $j_0$ 的三参数递归

Mostowski 坍缩对 $j_0 : L_\kappa \to L_\pi$（$\Sigma_1$-初等）的递归参数：

- **参数 $\kappa$**：取自反射类 $A^K_\alpha$ 的"主基数"，要求 $\kappa$ 在某 $\bar\kappa < K$ 处稳定，即 $\langle\kappa,\rho,\vec D\rangle \in \mathfrak X^\alpha_X$ 中 $\vec D$ 取 $<_L$-最小；
- **参数 $\pi$**：$\pi = \mathrm{crit}(j_0)$，由 Mahlo 集 $\mathfrak M^\alpha_X$ 选定，满足

$$\mathfrak M^\alpha_X := \{\langle\kappa,\rho\rangle : \exists \vec D\,\langle\kappa,\rho,\vec D\rangle \in \mathfrak X^\alpha_X\}$$

且 $C(\alpha,\pi)\cap\kappa = \pi$，$X,\alpha\in C(\alpha,\pi)$；
- **参数 $\alpha$（递归条件）**：(1) $\alpha\in C(\alpha,\pi)$；(2) 嵌套实例 $X' \subset X$ 已良定义；(3) 对 $\xi\in C(\xi,\kappa)\cap[\beta,\alpha)$，$\kappa$ 在 $\mathfrak M^\xi_X$ 中是 $\sigma\text{-}\Pi^1_{m-1}$-可约；(4) $j_0(\pi)=\kappa$ 在 $L_K$ 中可定义；
- **折叠值**：$\Psi^\alpha_X(\kappa) = \pi$，且 $\Psi^\alpha_X$ 在 $\alpha$ 上单调连续；
- **反射类 $\mathfrak R^\alpha$**：第 $\alpha$ 层反射类，由所有满足上述递归的 $\langle\kappa,\rho\rangle$ 组成；
- **强度上界**：$\mathrm{PTO} = \Pi^1_1\text{-CA}_0 + \Pi^1_2\text{-BI}$。

Stegert ψ 框架中 $j_0:L_\kappa\to L_\pi$ 是 $\Sigma_1$-初等坍缩对：
- **参数 $\kappa$**：取自反射类 $A^K_\alpha$ 中的"主基数"，要求 $\kappa$ 在 $\bar\kappa<K$ 处稳定；
- **参数 $\pi$**：$\pi=\mathrm{crit}(j_0)$，由 Mahlo 集 $\mathfrak M^\alpha_X$ 选定，满足 $\pi<\kappa$ 且 $L_\pi\prec_{\Sigma_1}L_\kappa$；
- **递归条件**：(1) $\alpha\in C(\alpha,\pi)$；(2) 嵌套实例 $X^\prime$ 已良定义；(3) $j_0(\pi)=\kappa$ 在 $L_K$ 中可定义；
- **折叠值**：$\Psi^\alpha_X(\kappa)=\pi$，并要求 $\Psi^\alpha_X$ 单调、连续；
- **强度**：完整 Stegert 系统 PTO $=\Pi^1_1\text{-CA}_0+\Pi^1_2\text{-BI}$ 上界。
