# Buchholz $\psi$（BOCF）例子

> 出处：第二部分 / 序数折叠函数。BOCF 仅使用加法运算与 $\psi_\nu$，初始集合 $C_\nu^0(\alpha)=\Omega_\nu$，$\psi_\nu(\alpha)=\min\{\beta\notin C_\nu(\alpha)\}$。

## 起步（仅 $\psi=\psi_0$）

约定 $\psi^B(0)=1$。

| 输入 | $\psi^B$ 输出 |
| --- | --- |
| $0$ | $1$ |
| $\psi(0)=1$ | $\omega$ |
| $\psi(\psi(0))$ | $\omega^\omega$ |
| $\psi(\psi(\psi(0)))$ | $\omega^{\omega^\omega}$ |
| $\Omega$ | $\varepsilon_0$（即 $\psi^M(0)$） |

可见：BOCF 在 $\Omega$ 之前才达到 MOCF 的起点。

## 含 $\Omega$ 阶段

| 输入 | $\psi^B$（与 $\psi^M$ 对照） |
| --- | --- |
| $\Omega$ | $\psi^M(0)=\varepsilon_0$ |
| $\Omega+1$ | $\varepsilon_0\cdot\omega$ |
| $\Omega\cdot 2$ | $\psi^M(1)=\varepsilon_1$ |
| $\Omega\cdot n$ | $\varepsilon_{n-1}$ |
| $\Omega\cdot\Omega = \Omega^2$ | $\psi^M(\Omega) = \zeta_0$ |
| $\Omega^3$ | $\psi^M(\Omega^2)=\eta_0$ |
| $\Omega^\omega$ | $\psi^M(\Omega^\omega) = \mathrm{HCO}$（首次追平） |
| $\Omega^\Omega$ | $\psi^M(\Omega^\Omega) = \Gamma_0$ |
| $\varepsilon_{\Omega+1}$ | BHO |

**规律**：MOCF 中的 $\Omega^\alpha$ $\Leftrightarrow$ BOCF 中的 $\Omega^{1+\alpha}$；当 $\alpha$ 为极限序数时，BOCF/MOCF 一致。

## 含下标 $\Omega_\nu$ 与 $\psi_\nu$

| BOCF | MOCF |
| --- | --- |
| $\psi^B(\Omega_2)$ | $\psi^M(\psi_1^M(0))$ |
| $\psi^B(\Omega_2^2)$ | $\psi^M(\Omega_2)$ |
| $\psi^B(\Omega_2^\omega)$ | $\psi^M(\Omega_2^\omega)$（追平） |
| $\psi^B(\Omega_3)$ | $\psi^M(\psi_2^M(0))$ |
| $\psi^B(\Omega_n)$ | $\psi^M(\psi_{n-1}^M(0))$ |
| $\psi^B(\Omega_\omega)$ | $\psi^M(\Omega_\omega) = $ BO |

## 极限：EBO

引入递归不可达序数 $I$（满足 $I=\Omega_I$）：
- BOCF：$\psi^B(I) = \psi^B(\Omega_{\Omega_{\dots}})$
- MOCF：$\psi^M(\psi_I^M(0)) = $ EBO
- 共同结论：$\psi^B(I) = \psi^M(\psi_I(0)) = $ EBO

## 标准展开链（仅 BOCF）

$$\psi(0)=1 \to \psi(\psi(0))=\omega \to \psi(\Omega)=\varepsilon_0 \to \psi(\Omega^\Omega)=\Gamma_0$$
$$\to \psi(\Omega^{\Omega^\omega}) = \mathrm{SVO} \to \psi(\Omega_2) \to \psi(\Omega_\omega)=\mathrm{BO} \to \psi(I)=\mathrm{EBO}.$$

## 与 FGH 对照（BOCF 表达）

- $f_{\psi(\Omega^\omega)}(n) \approx f_{\omega+1}(n)$
- $f_{\psi(\Omega^\Omega)}(n) \approx f_{\Gamma_0}(n)$
- $f_{\psi(\Omega_\omega)}(n) \approx g_{\psi(\Omega_\omega)}(n)$（FGH 与 SGH 在 BO 处追平）
