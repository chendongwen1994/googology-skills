# Veblen 函数 · 序元/扩展序元 例子

> 出处：第二部分 / Veblen函数。序元 Veblen 允许位置坐标本身为序数；扩展形式（梅天狸规则）允许嵌套坐标。

## 序元 Veblen $\varphi(1@\alpha)$

- $\varphi(1@n) = \Phi_n$（即 $n$ 元 Veblen 起点）
- $\varphi(1@\omega) = $ SVO
- $\varphi(1@(\omega+1))$
- $\varphi(1@\omega^\omega)$
- $\varphi(1@\varepsilon_0)$
- $\varphi(1@\Gamma_0)$
- $\varphi(1@\mathrm{SVO})$
- $\varphi(1@\varphi(1@\omega))$
- 极限：$\varphi(1@\alpha)$ 当 $\alpha$ 等于某个 $\varphi(1@\beta)$ 不动点

## 扩展序元 Veblen（坐标对）

引入二元位置坐标 $(a,b)$，按字典序排序：
- $\varphi(1@(0,1)) = \varphi(1@(\omega))$ 类
- $\varphi(1@(1,0)) = $ LVO

LVO（Large Veblen Ordinal）：
$$\mathrm{LVO} = \varphi(1@(1,0)) = \min\{\alpha:\varphi(1@\alpha)=\alpha\}.$$
基本列：$\mathrm{LVO}[n] = \varphi(1@\mathrm{LVO}[n-1])$，$\mathrm{LVO}[0]=0$。

```
LVO[0] = 0
LVO[1] = φ(1@0) = 1
LVO[2] = φ(1@1) = ω
LVO[3] = φ(1@ω) = SVO
LVO[4] = φ(1@SVO)
...
```

## 弱 Veblen 函数 $\phi$

弱化版本：仅取上一层不动点序列，不取"公共"不动点。差异自序元层显现。

| 标准 $\varphi$ | 弱 $\phi$（对应） |
| --- | --- |
| $\varphi(\omega,0)$ | $\phi(\omega,0)$（一致） |
| $\varphi(1@\omega) = $ SVO | $\phi(1@\omega) = $ SVO（弱形式仍可达） |
| $\varphi(1@(1,0)) = $ LVO | 弱形式更难直接命名 LVO |

## 至 BHO

LVO 之上扩展序元 Veblen 仍可定义有限层级：
- $\varphi(1@(1,0,0))$
- $\varphi(1@(1@(1,0)))$
- 极限达到 BHO 之前的"所有有限可写出 Veblen 表达式"层

进入 BHO 需引入 OCF（参见 Madore_ψ_例子.md）。

## 与 OCF 对照

| 形式 | OCF |
| --- | --- |
| SVO | $\psi(\Omega^{\Omega^\omega})$ |
| LVO | $\psi(\Omega^{\Omega^\Omega})$ |
| 扩展序元 Veblen 极限 | $\psi(\Omega\uparrow\uparrow\omega)$（之下） |
| BHO | $\psi(\varepsilon_{\Omega+1})$ |
