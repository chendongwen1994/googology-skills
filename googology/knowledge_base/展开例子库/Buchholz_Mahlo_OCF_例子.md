# Buchholz Mahlo OCF 例子

## 1. 设置

引入 $M$（Mahlo 类）、$\chi$（在 $M$ 中挑选正则 / 不可达基数的函数）：

$$\chi(\alpha) := \min\{\pi \in M : C^\chi(\alpha, \pi) \cap M \subseteq \pi\}$$

## 2. ψ 折叠

在 $\chi$ 之下叠加 $\psi$：

$$\psi_\pi(\alpha) := \min\{\beta < \pi : C(\alpha, \beta) \cap \pi \subseteq \beta\}$$

## 3. 关键值

- $\chi(0)$ = 第一个 Mahlo 之下的"标记"；
- $\psi(\chi(\varepsilon_{M+1})) = \mathrm{PTO}(\mathrm{KPM}_0)$（弱版本）。

## 4. 直觉

Mahlo 的"不可达基数集为平稳"特性 → OCF 中 $\chi$ 提供"对每个层级 $\alpha$ 都有一个新正则 $\pi$"。

## 5. χ 与 ψ 的精细嵌套层

§16.13 给出 Buchholz Mahlo OCF 的精确定义（弱 Mahlo 基数 $M$）。
- **基础对象**：$R:=\{\alpha:\omega<\alpha\le M,\,\alpha\text{ 正则}\}$；$M^\Gamma:=\min\{\gamma\in\mathrm{SC}:M<\gamma\}=M\cup\{M\}$ 在 $+,\phi$ 下的闭包；$\mathrm{SC}_M(\gamma):=\mathrm{SC}(\gamma)\cap M$；$\Omega_0:=0$，$\Omega_\sigma:=\aleph_\sigma\,(\sigma>0)$。约定 $\kappa,\pi,\tau\in R$。
- **闭包 $C(\alpha,\beta)$**：$\beta\cup\{0,M\}$ 在 $+,\phi,\Omega$ 与 $\psi\!\restriction\!\alpha$ 下的闭包，其中
$$\mathrm{dom}(\psi\!\restriction\!\alpha):=\{(\pi,\xi):\xi<\alpha,\,\pi\in R,\,\pi,\xi\in C(\xi,\psi_\pi\xi)\},\quad(\psi\!\restriction\!\alpha)(\pi,\xi):=\psi_\pi\xi.$$
- **折叠 $\psi_\kappa\alpha$ 与分支 $D_\kappa(\alpha)$**：
$$\psi_\kappa\alpha:=\min\{\beta\in D_\kappa(\alpha):C(\alpha,\beta)\cap\kappa\subseteq\beta\}$$
$$D_\kappa(\alpha):=\begin{cases}\{\beta\in R:\alpha\in C(\alpha,M)\Rightarrow\alpha\in C(\alpha,\beta)\}&\kappa=M\\{\beta:\kappa\in C(\alpha,\kappa)\Rightarrow\kappa\in C(\alpha,\beta)\}&\kappa<M\end{cases}$$
缩写 $C_\kappa(\alpha):=C(\alpha,\psi_\kappa\alpha)$。
- **嵌套折叠规则的语义**：$\kappa=M$ 时 $D_M(\alpha)$ 强制 $\beta\in R$（即 $\beta$ 必须是正则基数）——这正是 Mahlo "正则基数集为 stationary" 的反射在 OCF 上的体现，故每次 $\psi_M\alpha$ 都"挑出一个新的不可达 $\beta$"，扮演了文献中外层 $\chi$-函数的角色；$\kappa<M$ 时只需 $\kappa$ 的可达性传递到 $\beta$，是普通 Bachmann 折叠。
- **PTO 推导**：
$$\mathrm{PTO}(\mathrm{KPM})=\psi_{\Omega_1}(\varepsilon_{M+1})\qquad(\text{式 16.165})$$
即 $\mathrm{KPM}$ 的证明论序数恰为在 $\Omega_1$ 上对 $\varepsilon_{M+1}$（$M$ 之上的第一个 $\varepsilon$ 数）做一次 $\psi$-坍缩。
