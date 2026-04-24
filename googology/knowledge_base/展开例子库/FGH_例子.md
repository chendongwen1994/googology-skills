# FGH 例子

> 出自 **第一部分 大数入门 / 增长率**。给出 FGH 主要节点 $f_\alpha$ 的展开式与量级估计。

## 有限层

- $f_0(n)=n+1$
- $f_1(n)=f_0^n(n)=n+n=2n$
- $f_2(n)=f_1^n(n)=2^n\cdot n$
  - 例：$f_2(3)=8\cdot 3=24$；$f_2(64)\approx 1.18\times 10^{21}$
- $f_3(n)=f_2^n(n)\approx 2\uparrow\uparrow n$ 量级
  - 例：$f_3(3)\approx 2^{2^{2\cdot 3}}\cdot\dots\approx 2.4\times 10^{19728}$
- $f_m(n)\approx 2\uparrow^{m-1} n$（更精确：$f_m(n)<2\uparrow^m n<f_{m+1}(n)$）

## $\omega$ 层

- $f_\omega(n)=f_n(n)\approx n\uparrow^{n-1}n\approx 2\uparrow^n n$
  - $f_\omega(2)=f_2(2)=8$
  - $f_\omega(3)=f_3(3)\approx 2.4\times 10^{19728}$
  - $f_\omega(64)\approx 64\uparrow^{63} 64$，远超 Graham 数 $G(1)$。

## $\omega+k$ 层（Graham 区）

- $f_{\omega+1}(n)=f_\omega^n(n)$
  - $f_{\omega+1}(64)\gtrsim G(64)$（**Graham 数**所在层）
- $f_{\omega+2}(n)=f_{\omega+1}^n(n)$，远超 Graham。
- $f_{\omega\cdot 2}(n)=f_{\omega+n}(n)$
- $f_{\omega^2}(n)=f_{\omega\cdot n}(n)$，对应线性数阵 $F_{0,0,1}$。
- $f_{\omega^\omega}(n)=f_{\omega^n}(n)$，对应 BEAF 经典三元数阵极限。

## $\varepsilon_0$ 层

- $f_{\varepsilon_0}(n)=f_{\varepsilon_0[n]}(n)=f_{\omega\uparrow\uparrow n}(n)$
  - $f_{\varepsilon_0}(1)=f_\omega(1)=f_1(1)=2$
  - $f_{\varepsilon_0}(2)=f_{\omega^\omega}(2)=f_{\omega^2}(2)=f_{\omega\cdot 2}(2)=f_{\omega+2}(2)=\dots$（已远超指数塔范围）
  - $f_{\varepsilon_0}(3)=f_{\omega^{\omega^\omega}}(3)$，对应 Goodstein / Hydra 不动点级别。
- $f_{\varepsilon_0}$ 是 PrSS、Goodstein、Hydra 等记号的强度极限。

## 量级速查

| $\alpha$ | $f_\alpha(n)$ 量级 |
| --- | --- |
| $m$（有限） | $\sim 2\uparrow^{m-1}n$ |
| $\omega$ | $\sim n\uparrow^n n$ |
| $\omega+1$ | Graham 函数 |
| $\omega^2$ | 线性数阵 $\omega^2$ 段 |
| $\omega^\omega$ | BEAF 三元 |
| $\varepsilon_0$ | Goodstein / Hydra |
