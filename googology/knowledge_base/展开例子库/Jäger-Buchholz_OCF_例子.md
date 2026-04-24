# Jäger-Buchholz OCF 例子

## 1. 思路

将 Jäger 的不可达 OCF 用 Buchholz 的 $C$-集合归纳风格重写：
- 用统一的"集合归纳"代替分散的 $\psi_\pi$ 定义；
- 项更紧凑，证明更模块化。

## 2. 等价性

与 Jäger OCF 给出**相同**的可数序数集合，对应同一 PTO(KPi)。

## 3. 优势

- 易扩展到 Mahlo / 弱紧致 / 反射层；
- Rathjen 后续的所有大 OCF 沿用此模式。

## 5. Jäger-Buchholz 参数化差异

**定义 16.19（Jäger-Buchholz ψ）**：考虑 $\mathrm{ZFC} + \mathrm{IC}$（存在弱不可达基数）。令 $I$ 为最小弱不可达基数，$\mathrm{Reg}_I$ 为 $\le I$ 的所有正则基数集。类函数 $\psi : \mathrm{Reg}_I \times \mathrm{On} \to \mathrm{On}$ 与序数集 $\mathrm{Cl}(\alpha,\beta) \subseteq \mathrm{On}$ 递归定义：

$$
\mathrm{Cl}_0(\alpha,\beta) := \beta \cup \{0,I\},
$$

$$
\begin{aligned}
\mathrm{Cl}_{n+1}(\alpha,\beta) := &\{\xi+\zeta \mid \xi,\zeta \in \mathrm{Cl}_n(\alpha,\beta)\} \\
&\cup \{\phi_\xi(\zeta) \mid \xi,\zeta \in \mathrm{Cl}_n(\alpha,\beta)\} \\
&\cup \{\Omega_\xi \mid \xi \in \mathrm{Cl}_n(\alpha,\beta)\} \\
&\cup \{\psi_\pi(\xi) \mid \xi \in \mathrm{Cl}_n(\alpha,\beta) \cap \alpha \land \pi \in \mathrm{Cl}_n(\alpha,\beta) \cap \mathrm{Reg}_I\},
\end{aligned}
$$

$$
\mathrm{Cl}(\alpha,\beta) := \bigcup_{n<\omega} \mathrm{Cl}_n(\alpha,\beta),
$$

$$
\psi_\kappa(\alpha) := \min\{\xi \in \mathrm{On} \mid \kappa \in \mathrm{Cl}(\alpha,\xi) \land \mathrm{Cl}(\alpha,\xi) \cap \kappa \subseteq \xi\}.
$$

其中 $\phi$ 为 Veblen 函数，$\Omega_0 := 0$，$\Omega_\alpha := \aleph_\alpha$（$\alpha > 0$），缩写 $\psi_\kappa(\alpha) := \psi(\kappa,\alpha)$。

**与 Jäger ψ 对比**：
- Jäger ψ 用 $M_0$（最小 Mahlo 基数）和 $I_\alpha$ 不可达枚举层级；
- Jäger-Buchholz ψ 仅用单个弱不可达 $I$，去除 $I_\alpha$ 层级，简化为标准 Buchholz 风格闭包；
- 折叠条件 $\kappa \in \mathrm{Cl}(\alpha,\xi) \land \mathrm{Cl}(\alpha,\xi) \cap \kappa \subseteq \xi$ 是经典 Madore 条件。

**强度**：$\psi_{\Omega_1}(\varepsilon_{I+1}) = \mathrm{PTO}(\mathrm{KPi})$，与 Jäger 系统等同。

Jäger-Buchholz OCF 在 Jäger 不可达 OCF 基础上调整参数化：
- **Jäger 原版**：用 $\Omega_i$ 序列加单一 $I$，闭包 $C(\alpha,\beta)$ 仅含算术与 $\psi$ 项；
- **Buchholz 改造**：引入 $\Omega_\xi$ 索引可由 $\psi$ 生成（$\xi\in C$），并把 $I$ 替换为"可达基数类" $\mathrm{Reg}$；
- **效果**：项空间更紧凑，递归终止条件由 $\xi\in C(\alpha,\Omega_\xi)$ 控制；
- **强度**：与 Jäger 原版相同，均为 $\mathrm{KPi}$，PTO $=\psi_\Omega(\varepsilon_{I+1})$；
- **优势**：Buchholz 参数化便于推广到 Mahlo / 弱紧致情形（见 §16.13/16.16）。
