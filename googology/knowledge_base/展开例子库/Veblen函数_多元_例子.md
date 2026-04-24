# Veblen 函数 · 多元 例子

> 出处：第二部分 / Veblen函数。多元 $\varphi(\alpha_n,\dots,\alpha_0)$ 通过"对最右非零位左邻取不动点"递归定义。

## 三元 $\varphi(\alpha,\beta,\gamma)$

- $\varphi(0,\beta,\gamma) = \varphi(\beta,\gamma)$（退化为二元）
- $\varphi(1,0,0) = \Gamma_0$（FSO）
- $\varphi(1,0,1) = \Gamma_1$
- $\varphi(1,0,\beta) = \Gamma_\beta$（$\Gamma$ 函数）
- $\varphi(1,1,0) = $ 第一个 $\Gamma$-不动点 $= \min\{\alpha:\Gamma_\alpha=\alpha\}$
- $\varphi(2,0,0) = $ 第一个 $\varphi(1,\alpha,0)=\alpha$ 解
- $\varphi(\omega,0,0)$
- 极限 $\varphi(1,0,0,0) = $ AO

基本列示例：
$$\Gamma_0[n] = \varphi(\Gamma_0[n-1],0)$$
$$\varphi(1,1,0)[n] = \varphi(1,0,\varphi(1,1,0)[n-1])$$

## 四元 $\varphi(\alpha,\beta,\gamma,\delta)$

- $\varphi(1,0,0,0) = $ AO（Ackermann 序数）
- $\varphi(1,0,0,\beta) = \beta$ 个 $\Gamma$-不动点的对角
- $\varphi(2,0,0,0)$
- $\varphi(1,0,0,0,0)$（五元起点）

## 一般有限元

记 $\Phi_n=\varphi(1,\underbrace{0,\dots,0}_{n})$（$n$ 元起点）：

| $n$ | $\Phi_n$ | 名称 |
| --- | --- | --- |
| $1$ | $\omega$ | — |
| $2$ | $\varepsilon_0$ | SCO |
| $3$ | $\Gamma_0$ | FSO |
| $4$ | $\varphi(1,0,0,0)$ | AO |
| $5$ | $\varphi(1,0,0,0,0)$ | — |
| $\omega$ | $\sup\{\Phi_n\}$ | SVO（属于序元 Veblen） |

## SVO

$$\mathrm{SVO} = \varphi(1@\omega) = \sup_n \varphi(1,\underbrace{0,\dots,0}_{n}).$$
基本列：$\mathrm{SVO}[n] = \Phi_n$。

## 与 OCF 对照

| 多元 Veblen | OCF |
| --- | --- |
| $\Gamma_0$ | $\psi(\Omega^\Omega)$ |
| $\varphi(1,0,0,0)$ | $\psi(\Omega^{\Omega^2})$ |
| $\varphi(1,0,0,0,0)$ | $\psi(\Omega^{\Omega^3})$ |
| SVO | $\psi(\Omega^{\Omega^\omega})$ |

## 与 FGH 对照

- $f_{\Gamma_0}(n) \sim$ 远超原始递归
- $f_{\mathrm{SVO}}(n)$：基本列 $\mathrm{SVO}[n]=\Phi_n$，故 $f_{\mathrm{SVO}}(n)=f_{\Phi_n}(n)$ 极速增长
