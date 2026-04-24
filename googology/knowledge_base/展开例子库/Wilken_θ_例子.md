# Wilken θ 例子

## 1. 思路

Wilken 给出 Bachmann/Buchholz 风格 OCF 的 $\theta$ 重表述，强调：
- 项的**规范形式**唯一性；
- $\theta$ 的多元参数与 Veblen 函数的"自然延拓"。

## 2. 关键

- 用 $\theta(\vec{\alpha}; \beta)$ 表示对参数向量 $\vec\alpha$ 与底数 $\beta$ 的多元 Veblen；
- 通过引入"空隙序数 (gap ordinal)"概念，在 $\Pi^1_1\text{-CA}_0$ 范围内给出更精细的项序。

## 3. 例

$\theta_\alpha 0$ 在 $\alpha < \Omega$ 时回到经典 Veblen $\varphi_\alpha 0$；
$\alpha \to \Omega^\beta$ 时上升到 $\Gamma$-层、$\Phi$-层。

## 5. 形式细节（PDF §16.6，定义 16.10）

**定义 16.10（Wilken's ϑ）**：令 $\Omega_0 \in \{1\} \cup \{\varepsilon_\alpha\}$，$\Omega_1 > \Omega_0$ 为不可数正则基数，对 $0 < i < \omega$，令 $\Omega_{i+1}$ 为 $\Omega_i$ 的后继基数。对 $0 < n < \omega$、$0 \le m < n$ 与 $\beta < \Omega_{m+1}$，递归定义集合 $C_m^n(\alpha, \beta)$：

$$\Omega_m \cup \beta \subseteq C_m^n(\alpha, \beta),$$

$$\xi, \eta \in C_m^n(\alpha, \beta) \Rightarrow \xi + \eta \in C_m^n(\alpha, \beta),$$

$$\xi \in C_m^n(\alpha, \beta) \cap \Omega_{k+2} \Rightarrow \vartheta_k^n(\xi) \in C_m^n(\alpha, \beta) \quad (m < k < n),$$

$$\xi \in C_m^n(\alpha, \beta) \cap \alpha \Rightarrow \vartheta_m^n(\xi) \in C_m^n(\alpha, \beta),$$

$$\vartheta_m^n(\alpha) = \min\bigl(\{\xi < \Omega_{m+1} \mid C_m^n(\alpha, \xi) \cap \Omega_{m+1} \subseteq \xi \land \alpha \in C_m^n(\alpha, \xi)\} \cup \{\Omega_{m+1}\}\bigr).$$

**$n$-不变性**：$n$ 的具体取值不影响函数行为：

$$\vartheta_0^1(\alpha) = \vartheta_0^2(\alpha) = \vartheta_0^3(\alpha) = \cdots,$$

故可省略 $n$，记作 $\vartheta_m(\alpha)$。

**ϑ-子项集（用于序数记号）**：对水平 $l$（$m \le l < n$）定义 $\vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi)$：

- 若 $\xi \in \Omega_m \cup \beta$（参数），$\vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi) := \emptyset$；
- 若 $\xi =_{NF} \xi_1 + \xi_2 > \Omega_m, \beta$，则 $\vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi) := \vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi_1) \cup \vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi_2)$；
- 若 $\xi = \vartheta_k^n(\eta)$（$m \le k < n$，$\eta \in C_m^n(\alpha, \beta) \cap \Omega_{k+2}$，$\xi \ge \beta$），

$$\vartheta\text{-}\mathrm{Sub}_{m,l}^n(\xi) := \begin{cases} \{\xi\} \cup \vartheta\text{-}\mathrm{Sub}_{m,l}^n(\eta) & l \le k \ \emptyset & l > k. \end{cases}$$

约定 $\vartheta\text{-}\mathrm{Sub}_{m,n}^n(\xi) := \emptyset$。

**$T_\tau$ 上的子项 $\mathrm{Sub}_m^\tau$ 与加性主部**：

- 参数 $\alpha < \tau$：$\mathrm{Sub}_m^\tau(\alpha) := \{\alpha\}$；
- $\alpha =_{NF} \xi + \eta > \tau$：$\mathrm{Sub}_m^\tau(\alpha) := \{\alpha\} \cup \mathrm{Sub}_m^\tau(\xi) \cup \mathrm{Sub}_m^\tau(\eta)$；
- $\alpha = \vartheta_k(\xi)$，$\xi \in T_\tau \cap \Omega_{k+2}$：

$$\mathrm{Sub}_m^\tau(\alpha) := \begin{cases} \{\alpha\} \cup \mathrm{Sub}_m^\tau(\xi) & k \ge m \ \{\alpha\} & k < m. \end{cases}$$

$m$ 级加性主部与最大值：

$$P_m(\alpha) := \mathrm{Sub}_m^\tau(\alpha) \cap P \cap [\Omega_m, \Omega_{m+1}), \qquad \alpha *_m := \max(P_m(\alpha) \cup \{0\}).$$

参数集合：$\mathrm{Par}^\tau(\alpha) := \mathrm{Sub}_0^\tau(\alpha) \cap \tau$。
