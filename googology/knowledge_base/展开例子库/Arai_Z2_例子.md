# Arai Z2 OCF 例子

## 1. 目标

为完全二阶算术 $Z_2$ 提供 OCF。

## 2. 关键参数

- $I_N$ = 满足 $L_{I_N} \models \mathrm{KP}\omega + \Pi_N\text{-Collection} + (V=L)$ 的序数；
- 谓词族 $\{\mathrm{St}_i\}_{0 < i \leq N}$：$i$-精明 / $i$-稳定基数；
- $\mathrm{St}_0$ = 不可数基数；
- $\mathrm{SSt}_i := \{\alpha^{\dagger i} : \alpha \in \mathrm{Ord}\}$；$\mathrm{LSt}_i = \mathrm{St}_i \setminus \mathrm{SSt}_i$。

## 3. 关键定义

- $C^a(\beta)$ 闭于 $0, \Omega, I_N, +, \varphi$，$\dagger^i$ 算子，$\psi^f_{i,\pi}, \psi_{I_N}$；
- $Mh^a_{i,c}(\xi)$："$i$-Mahlo 度 $\xi$" 类；
- $\psi^f_{i,\pi}(a) := \min\{\kappa < \pi : \kappa \in Mh^a_{i,0}(f) \land C^a(\kappa) \cap \pi \subseteq \kappa\}$。

## 4. 强度

PTO($Z_2$) 等于 $N \to \infty$ 时 $\psi_\Omega(\varepsilon_{I_N+1})$ 类极限，等价于 KPω + 全 $\Pi_n$-Collection。

## 5. 关键创新

- $\dagger^i$：编码 $i$-稳定层；
- 多元 $\theta$ 函数 $\tilde\theta_b(\xi; \Lambda)$：模 $\Lambda$ 的"指数迭代"；
- Mostowski 坍缩 $\alpha[\rho/S]$：把 $S \in \mathrm{St}$ 替换为 $\rho \in \Psi_S$。

## 5. 关键技术细节（基于 PDF §16.29）

### 5.1 基底设定

$\Omega := \omega^{\mathrm{CK}}_1$ 为最小递归正则序数，$\psi_\Omega$ 为折叠函数 $\psi_\Omega(\alpha) < \Omega$。$I_N$ 是序数项，表示满足 $L_{I_N} \models \mathrm{KP}\omega + \Pi_N\text{-Collection} + (V = L)$ 的序数。

工作于 $\mathrm{ZFC}(\{\mathrm{St}_i\}_{0 < i \leq N})$，其中：
- $\mathrm{St}_0$ = 小于 $I_N$ 的不可数基数集合；
- $\Omega < I_N$ 均为强临界数；
- $\mathrm{St}_{i+1} \subset \mathrm{St}_i$，每个 $\mathrm{St}_i$ 是 $I_N$ 下方的无界序数类，$\Omega < \min(\bigcup_{0 < i \leq N} \mathrm{St}_i)$；
- $\alpha^{\dagger i}$ := $\mathrm{St}_i$ 中大于 $\alpha$ 的最小序数（若 $\alpha \geq I_N$ 则 $\alpha^{\dagger i} := I_N$），$\alpha^\dagger := \alpha^{\dagger 1}$；
- $\mathrm{SSt}_i := \{\alpha^{\dagger i} : \alpha \in \mathrm{ON}\}$，$\mathrm{LSt}_i := \mathrm{St}_i \setminus \mathrm{SSt}_i$。

直观：$\kappa \in \mathrm{St}_i$（$i > 0$）表示 $\kappa$ 是 $i$-精明基数（或 $i$-稳定序数）；$\mathrm{SSt}_i / \mathrm{LSt}_i$ 区分后继 $i$-稳定与极限 $i$-稳定；$\mathrm{St}_0$ 表示不可数基数（或递归正则序数及其极限）。

### 5.2 多元 $\tilde\theta$ 函数

对强临界数 $\Lambda \leq I_N$，引入 $\tilde\theta_b(\xi; \Lambda) < \Gamma(I_N)$（$\xi < \Gamma(I_N)$，$b < \Lambda$），为以 $\Lambda$ 为底的指数 $\tilde\theta_1(\xi; \Lambda) = \Lambda^\xi$ 的 $b$ 次迭代。"Mahlo 度" $m(\pi)$（对 $\pi < S \in \mathrm{St}_i$）定义为有限函数 $f : I_N \to \Gamma(I_N)$。

### 5.3 同时归纳定义 $C^a(\beta)$、$Mh^a_{i,c}(\xi)$、$\psi^f_{i,\pi}(a)$

对 $a < \varepsilon(I_N)$、$\beta, c < I_N$、$\xi < \Gamma(I_N)$，基于序数 $a$ 的递归同时定义 $C^a(\beta) \subset \Gamma(I_N)$、$Mh^a_{i,c}(\xi) \subset (I_N + 1)$（$i > 0$）、$\psi_{I_N}(a) \leq I_N$、$\psi^f_\kappa(a) \leq \kappa$：

**$C^a(\beta)$ 的归纳定义**：
- (a) $\{0, \Omega, I_N\} \cup \beta \subset C^a(\beta)$，$\Omega \in \mathrm{SSt}_0$；
- (b) $x, y \in C^a(\beta) \Rightarrow x + y, \varphi xy \in C^a(\beta)$；
- (c) 若 $\pi \in C^a(\beta) \cap \mathrm{SSt}_0 \cap I_N$，$b \in C^a(\beta) \cap a$，$\{\pi, b\} \subset C^b(\alpha)$，则 $\alpha = \psi_\pi(b) \in C^a(\beta)$；
- (d) $b \in C^a(\beta) \cap a \Rightarrow \psi_{I_N}(b) \in C^a(\beta) \cap (\mathrm{LSt}_N \cup \{I_N\})$；
- (e) $\alpha \in C^a(\beta) \cap I_N \Rightarrow \forall 0 < i \leq N\ \alpha^{\dagger i} \in C^a(\beta) \cap \mathrm{SSt}_i$；
- (f) $\alpha = \psi^f_\pi(b)$，$b < a$，$f : I_N \to \Gamma(I_N)$ 有限，$\{\pi, b\} \cup \mathrm{fld}(f) \subset C^a(\beta) \cap C^b(\alpha)$ $\Rightarrow \alpha \in C^a(\beta)$。

**$Mh^a_{i,c}(\xi)$ 的定义**（$0 < i \leq N$，对 $\pi < I_N$ 主归纳，对 $c$ 辅助归纳）：

$$\pi \in Mh^a_{i,c}(\xi) :\Leftrightarrow \pi \in \mathrm{LSt}_{i-1},\ \{a, c, \xi\} \subset C^a(\pi),\ \text{且}$$
$$\forall f, g\, \big(f <^{I_N}_c \xi\ \&\ \mathrm{fld}(f, g) \subset C^a(\pi)\ \&\ \pi \in Mh^a_{i,0}(g_c) \Rightarrow \pi \in M(Mh^a_{i,0}(g_c \ast f^c))\big)$$

其中 $\alpha \in M(A) \Leftrightarrow A \cap \alpha$ 在 $\alpha$ 中平稳；$Mh^a_{i,c}(f) := \bigcap \{Mh^a_{i,d}(f(d)) : c \leq d \in \mathrm{supp}(f)\}$，约定 $Mh^a_{i,c}(\emptyset) := \mathrm{LSt}_{i-1}$。

**折叠 $\psi^f_{i,\pi}(a)$**：

$$\psi^f_{i,\pi}(a) := \min\big\{\kappa < \pi : \kappa \in Mh^a_{i,0}(f),\ C^a(\kappa) \cap \pi \subset \kappa,\ \{\pi, a\} \cup \mathrm{fld}(f) \subset C^a(\kappa)\big\}$$

若不存在则令 $\psi^f_{i,\pi}(a) := \pi$。

**边界折叠**：

$$\psi_\Omega(a) := \min(\{\Omega\} \cup \{\beta : C^a(\beta) \cap \Omega \subset \beta\})$$
$$\psi_{I_N}(a) := \min(\{I_N\} \cup \{\kappa \in \mathrm{LSt}_N : C^a(\kappa) \cap I_N \subset \kappa\})$$

### 5.4 Mostowski 坍缩与 $\mathrm{OT}(I_N)$

定义 $\rho \prec \sigma$ 为关系 $\{(\rho, \sigma) : \exists f, a\ (\rho = \psi^f_\sigma(a))\}$ 的传递闭包。对 $S \in \mathrm{SSt}_i$ 和 $\rho \prec S$，由 $M_\rho := C^b(\rho)$ 给出（$b = p_0(\alpha)$），Mostowski 坍缩 $M_\rho \ni \alpha \mapsto \alpha[\rho/S]$ 把序数项 $\alpha \in M_\rho$ 同构地映射为 $\alpha[\rho/S] < S$。

坍缩与构造子可交换：
$$(\psi^f_\kappa(a))[\rho/S] = \psi^{f[\rho/S]}_{\kappa[\rho/S]}(a[\rho/S]),\quad (I_N)[\rho/S] = I_N[\rho]$$

### 5.5 比较关系 $\beta < \alpha$

对强临界 $\beta, \alpha \in \mathrm{OT}(I_N) \cap I_N$，$\beta < \alpha$ 由若干情形递归判定，包括：
- 通过 $\dagger$ 链与 $\mathrm{St}_i$ 等级比较；
- 对 $\beta = \psi^f_\pi(b),\ \alpha = \psi^g_\kappa(a)$，按 $(b, a)$、$(\pi, \kappa)$、$(f, g)$ 字典序与 $K_\beta, K_\alpha$ 集合比较；
- 通过 Mostowski 坍缩参数 $(\rho, \tau)$ 比较坍缩项。

并定义 $\pi \preceq_R \kappa$ 用于 $L(S) := \{\alpha \in \mathrm{OT}(I_N) : \alpha \prec_R S\}$。

### 5.6 强度定理

对每个 $N$：

$$\mathrm{PTO}(\Delta^1_{N+2}\text{-CA} + \mathrm{BI}) = \mathrm{PTO}(\Sigma^1_{N+2}\text{-AC} + \mathrm{BI}) = \mathrm{PTO}(\Sigma^1_{N+2}\text{-DC} + \mathrm{BI})$$
$$= \mathrm{PTO}(\mathrm{KP}\omega + \Pi_N\text{-Collection})_{\Sigma^\Omega_1} = \psi_\Omega(\varepsilon_{I_N + 1}) \tag{16.653}$$

取 $N \to \infty$ 极限：

$$\psi_\Omega(I_\omega) := \sup\{\psi_\Omega(I_N) : 0 < N < \omega\} = \mathrm{PTO}(Z_2) = \mathrm{PTO}(\mathrm{ZFC} - \mathrm{Power})_{\Sigma^\Omega_1} \tag{16.654}$$
