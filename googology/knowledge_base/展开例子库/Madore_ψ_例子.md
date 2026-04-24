# Madore OCF（$\psi$）例子

> 出处：第二部分 / 序数折叠函数。Madore $\psi$ 定义见精简版 §2-§5。本文按"含递归 / 含 $\Omega$ / 含 $\Omega_n$ / 含 $\Omega_\alpha$"四阶段给出展开。

## 阶段 A：仅含递归序数 + $\Omega$

约定 $C^0(\alpha)=\{0,1,\omega,\Omega\}$，$\psi(\alpha)=\min\{\beta\notin C(\alpha)\}$。

### 起步

| 输入 $\alpha$ | $\psi(\alpha)$ |
| --- | --- |
| $0$ | $\varepsilon_0$ |
| $1$ | $\varepsilon_1$ |
| $2$ | $\varepsilon_2$ |
| $\omega$ | $\varepsilon_\omega$ |
| $\varepsilon_0$ | $\varepsilon_{\varepsilon_0}$ |
| $\Omega$ | $\zeta_0$ |
| $\Omega+1$ | $\varepsilon_{\zeta_0+1}$ |
| $\Omega\cdot 2$ | $\zeta_1$ |
| $\Omega\cdot n$ | $\zeta_{n-1}$ |
| $\Omega^2$ | $\eta_0$ |
| $\Omega^n$ | $\varphi(n+1,0)$ |
| $\Omega^\omega$ | $\varphi(\omega,0) = $ HCO |
| $\Omega^\Omega$ | $\Gamma_0$ |
| $\Omega^{\Omega^\omega}$ | SVO |
| $\Omega^{\Omega^\Omega}$ | LVO |
| $\Omega\uparrow\uparrow\omega$ | BHO 之下层 |
| $\varepsilon_{\Omega+1}$ | BHO |

## 阶段 B：含自然数下标 $\Omega_n$、$\psi_n$

引入 $\Omega_2,\Omega_3,\dots$ 与对应折叠函数 $\psi_n$。

| 输入 | 输出 |
| --- | --- |
| $\psi_1(0)$ | 第一个 $> \mathrm{BHO}$ 的关键序数 |
| $\psi(\psi_1(0))$ | $\psi(\Omega_2)$ |
| $\psi(\psi_2(0))$ | $\psi(\Omega_3)$ |
| $\psi(\psi_n(0))$ | $\psi(\Omega_{n+1})$ |

含 $\Omega_n$ 的 $\psi$ 取值进一步突破 BHO：
- $\psi(\Omega_2) = $ Bachmann-Howard 的下一阶
- $\psi(\Omega_2^2)$、$\psi(\Omega_2^{\Omega_2})$...

## 阶段 C：含序数下标 $\Omega_\alpha$

允许 $\Omega_\alpha$ 中 $\alpha$ 为任意序数；需指定递归共尾度 $\mathrm{cf}(\alpha)$ 决定基本列：
- $\mathrm{cf}(\Omega_{n+1}) = \Omega_{n+1}$
- $\mathrm{cf}(\Omega_\omega) = \omega$
- $\mathrm{cf}(\Omega_\Omega) = \Omega$

里程碑：

| 序数 | OCF 表达 |
| --- | --- |
| BO | $\psi(\Omega_\omega)$ |
| TFBO | $\psi(\psi_\omega(0))$ |
| BIO | $\psi(\Omega_\Omega)$ |
| EBO | $\psi(\Omega_{\Omega_{\Omega_\dots}})$ |

基本列示例：
$$\Omega_\omega[n] = \Omega_n$$
$$\psi(\Omega_\omega)[n] = \psi(\Omega_n)$$

## 阶段 D：MOCF 之外

要超越 EBO 需引入更强的非递归序数（递归不可达 $I$、Mahlo $M$ 等），见第三部分。
关键等式：$\psi^B(I) = \psi^M(\psi_I(0)) = $ EBO。

## 展开链总览

$$\varepsilon_0 \to \zeta_0 \to \Gamma_0 \to \mathrm{SVO} \to \mathrm{LVO} \to \mathrm{BHO} \to \psi(\Omega_2) \to \dots \to \mathrm{BO} \to \mathrm{TFBO} \to \mathrm{BIO} \to \mathrm{EBO}.$$
