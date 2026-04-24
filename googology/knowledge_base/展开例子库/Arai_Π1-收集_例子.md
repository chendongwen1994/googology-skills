# Arai Π1-收集 OCF 例子

## 1. 目标系统

$\mathrm{KP}\omega + \Pi_1\text{-Collection}$；等价于 $\Sigma^1_3\text{-DC} + \mathrm{BI}$。

## 2. 关键技术

- 引入 $I$ = 不可达基数项，$\dagger$ 算子（每应用一次"上提"到下一稳定段 $S_t$ 类）；
- $C^a(\beta)$ 闭于 $0, \Omega, I, +, \varphi, \psi_{S}^f$；
- 主参数 $a < \varepsilon(I)$。

## 3. 关键 PTO 上界

$$\mathrm{PTO}(\Sigma^1_3\text{-DC}+\mathrm{BI}) \leq \mathrm{PTO}(\mathrm{KP}\omega + \Pi_1\text{-Collection})_{\Sigma^\Omega_1} \leq \psi_\Omega(\varepsilon_{I+1})$$

## 4. 与 KPi 强度

KPω+Π1-Collection 的下界恰好与 KPi 一致，故同 PTO。

## 5. 形式细节（基于 PDF §16.28）

### 5.1 基底设定

工作于 $\mathrm{ZFC}(\mathrm{St})$，其中 $\mathrm{St}$ 是一元谓词符号。$\Omega < I$ 为强临界数（$> 0$ 且在二元 Veblen 函数 $\varphi_\alpha\beta$ 下封闭）。假设 $\mathrm{St}$ 是 $I$ 下方序数的无界类，$\Omega < \min \mathrm{St}$。

- $\alpha^\dagger$ := $\mathrm{St}$ 中大于 $\alpha$ 的最小序数；
- $\mathrm{SSt} := \{\alpha^\dagger : \alpha \in \mathrm{ON}\}$，$\mathrm{LS} := \mathrm{St} \setminus \mathrm{SSt}$；
- $\mathrm{np}(\alpha) = \max(\{\sigma \in \mathrm{LS} : \sigma \leq \alpha\} \cup \{\Omega\})$；
- $\alpha^{\dagger 0} := \alpha$，$\alpha^{\dagger(k+1)} := (\alpha^{\dagger k})^\dagger$。

变量约定：$a, b, c, \alpha, \beta, \ldots < \varepsilon(I)$；$\xi, \zeta, \eta, \ldots < \Gamma(I)$；$\pi, \kappa, \rho, \sigma, \tau, \lambda, \ldots \leq I$。

### 5.2 多元 $\theta$ 函数

为表示 $< \Gamma(I)$ 的序数，引入 $\theta_b(\xi; \alpha) < \Gamma(I)$（$\xi < \Gamma(I)$，$b, \alpha < I$），它是指数 $\theta_1(\xi; \alpha) = I^\xi \cdot \alpha$ 的 $b$ 次迭代。"Mahlo 度" $m(\pi)$ 定义为有限函数 $f : I \to \Gamma(I)$，$\mathrm{supp}(f) = \{c < I : f(c) \neq 0\}$ 有限。关系 $f <_c \xi$、限制 $f_c, f^c$、拼接 $g_c \ast f^c$ 见原文递归定义。

### 5.3 同时归纳定义 $D^a(X)$、$Mh^a_c(\xi)$、$\psi^f_\kappa(a)$

**$D^a(X)$ 的归纳定义**（对 $a < \varepsilon(I)$，$X \subset \Gamma(I)$）：
- (a) $\{0, \Omega, \Omega^\dagger, I\} \cup X \subset D^a(X)$；
- (b) $x, y \in D^a(X) \Rightarrow x + y, \varphi xy \in D^a(X)$；
- (c) $b \in D^a(X) \cap a \Rightarrow \psi_\Omega(b) \in D^a(X)$；
- (d) $b \in D^a(X) \cap a \Rightarrow \psi_I(b) \in D^a(X) \cap \mathrm{LS}$；
- (e) 若 $\pi \in \Psi_T \cup \{T\}$，$T \in D^a(X) \cap \mathrm{St}$，$b < a$，有限函数 $f$ 满足 $\{\pi, b, T\} \cup K(f) \subset D^a(X) \cap D^b(\alpha)$，则 $\alpha = \psi^f_\pi(b) \in D^a(X) \cap (\Psi_T \cup \{T\})$。

**$Mh^a_c(\xi)$ 的定义**（对 $\pi < I$ 主归纳，对 $c$ 辅助归纳）：

$$\pi \in Mh^a_c(\xi) :\Leftrightarrow \{\pi, a, c\} \cup K(\xi) \subset D^a(\pi)\ \&\ \forall f <_c \xi\, \forall g\, \big(K(f, g) \subset D^a(\pi)\ \&\ \pi \in Mh^a_0(g_c) \Rightarrow \pi \in M(Mh^a_0(g_c \ast f^c))\big)$$

且 $Mh^a_c(f) := \bigcap \{Mh^a_d(f(d)) : c \leq d \in \mathrm{dom}(f)\}$；其中 $\alpha \in M(A) \Leftrightarrow A \cap \alpha$ 在 $\alpha$ 中平稳。

**折叠 $\psi^f_\pi(a)$**：对 $a < S^\dagger$，$S \in \mathrm{St}$，$\pi \in \Psi_S \cup \{S\}$，

$$\psi^f_\pi(a) := \min\Big(\{\pi\} \cup \big\{\kappa \in Mh^a_0(f) \cap \pi : D^a(\kappa) \cap \pi \subset \kappa,\ \{\pi, a, S\} \cup K(f) \subset D^a(\kappa)\big\}\Big)$$

**边界折叠**：

$$\psi_\Omega(a) := \min(\{\Omega\} \cup \{\beta < \Omega : D^a(\beta) \cap \Omega \subset \beta,\ a \in D^a(\beta)\})$$
$$\psi_I(a) := \min(\{I\} \cup \{\kappa \in \mathrm{LS} : D^a(\kappa) \cap I \subset \kappa,\ a \in D^a(\kappa)\})$$

### 5.4 序数项 $\mathrm{OT}(I)$ 与 Mostowski 坍缩

定义项集 $\mathrm{OT}(I)$，子集 $\mathrm{SSt}, \mathrm{LS}$ 满足 $\mathrm{St} = \mathrm{SSt} \cup \mathrm{LS}$，集合 $\Psi_S$ ($S \in \mathrm{St}$)，$\mathrm{OT}(I)$ 上二元关系 $\alpha < \beta$，对 $\rho \in \Psi_S$ 的 Mostowski 坍缩 $E^S_\rho \ni \alpha \mapsto \alpha[\rho/S]$，其中 $E^S_\rho = \{\alpha \in \mathrm{OT}(I) : E_S(\alpha) < \rho\}$。坍缩与 $\psi, \dagger, \varphi, I[\cdot], +$ 可交换：

$$(\psi^f_\sigma(\alpha))[\rho/S] = \psi^{f[\rho/S]}_{\sigma[\rho/S]}(\alpha[\rho/S])$$

### 5.5 强度定理

$$\mathrm{PTO}(\Sigma^1_3\text{-DC} + \mathrm{BI}) \leq \mathrm{PTO}(\mathrm{KP}\omega + \Pi_1\text{-Collection})_{\Sigma^\Omega_1} \leq \psi_\Omega(\varepsilon_{I+1}) \tag{16.648}$$

下界与 $\mathrm{KPi}$ 一致，故同 PTO。
