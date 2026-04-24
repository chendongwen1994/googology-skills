# Veblen 函数 · 二元 例子

> 出处：第二部分 / Veblen函数。$\varphi(\alpha,\beta)$ 二元定义：$\varphi(0,\beta)=\omega^\beta$；$\varphi(\alpha+1,\cdot)$ 为 $\varphi(\alpha,\cdot)$ 不动点的枚举；极限 $\alpha$ 取公共不动点。

## ε 层（$\varphi(1,\beta)=\varepsilon_\beta$）

$$\varepsilon_0 = \omega^{\omega^{\omega^{\cdots}}} = \min\{\alpha:\omega^\alpha=\alpha\}.$$
基本列：$\varepsilon_0[n] = \underbrace{\omega^{\omega^{\cdot^{\cdot^\omega}}}}_{n\text{ 层}}$。

| 序数 | 表达 |
| --- | --- |
| $\varepsilon_1$ | $\sup\{\varepsilon_0,\varepsilon_0^{\varepsilon_0},\dots\}$ |
| $\varepsilon_2$ | $\varepsilon_1$ 之后下一个 $\omega^\alpha=\alpha$ 解 |
| $\varepsilon_\omega$ | $\sup\{\varepsilon_n\}$ |
| $\varepsilon_{\varepsilon_0}$ | $\varphi(1,\varepsilon_0)$ |

## ζ 层（$\varphi(2,\beta)=\zeta_\beta$）

$$\zeta_0=\varphi(2,0) = \min\{\alpha:\varepsilon_\alpha=\alpha\}.$$
基本列：$\zeta_0[n] = \underbrace{\varepsilon_{\varepsilon_{\dots_{\varepsilon_0}}}}_{n}$。

- $\zeta_1 = $ 第二个 $\varepsilon$-不动点
- $\zeta_\omega = \sup\{\zeta_n\}$

## η 层（$\varphi(3,\beta)=\eta_\beta$）

$$\eta_0 = \varphi(3,0)=\min\{\alpha:\zeta_\alpha=\alpha\}.$$
基本列：$\eta_0[n]=\underbrace{\zeta_{\zeta_{\dots_{\zeta_0}}}}_{n}$。

## 更高有限阶层 $\varphi(n,0)$

| $n$ | 名称 | 含义 |
| --- | --- | --- |
| $1$ | $\varepsilon_0$ | $\omega$ 的对角不动点 |
| $2$ | $\zeta_0$ | $\varepsilon$ 的对角不动点 |
| $3$ | $\eta_0$ | $\zeta$ 的对角不动点 |
| $4$ | $\varphi(4,0)$ | $\eta$ 的对角不动点 |
| $\omega$ | $\varphi(\omega,0)$ | 极限：HCO |

基本列：$\varphi(\omega,0)[n] = \varphi(n,0)$。

## 极限 $\Gamma_0$

$$\Gamma_0 = \varphi(1,0,0) = \min\{\alpha : \varphi(\alpha,0)=\alpha\}.$$
基本列（二元 Veblen 视角）：$\Gamma_0[n] = \varphi(\Gamma_0[n-1],0)$，$\Gamma_0[0]=0$。

```
Γ₀[0] = 0
Γ₀[1] = φ(0,0) = 1
Γ₀[2] = φ(1,0) = ε₀
Γ₀[3] = φ(ε₀,0)
Γ₀[4] = φ(φ(ε₀,0), 0)
...
```

## 与 FGH/SGH 的对照

- $f_{\varepsilon_0}(n) \approx n\uparrow\uparrow n$
- $f_{\zeta_0}(n) \approx n\uparrow\uparrow\uparrow n$
- $f_{\eta_0}(n) \approx n\uparrow\uparrow\uparrow\uparrow n$
- $f_{\varphi(\omega,0)}(n)\approx n\uparrow^n n$
