# Veblen 函数（精简版）

## 1. 序数不动点

设 $f:\mathrm{Ord}\to\mathrm{Ord}$ 严格递增连续，则其不动点构成无界类，可枚举为 $\mathrm{Fix}(f)_\alpha$。Veblen 函数体系的核心思想是：将"取不动点"作为操作符不断迭代，从而生成一族严格递增的序数函数。

## 2. Cantor 序数

定义 $\omega \to \omega^\omega \to \omega^{\omega^{\omega}} \to \dots$ 的极限为
$$\varepsilon_0 = \min\{\alpha : \omega^\alpha = \alpha\}.$$
推广为 $\varepsilon$-数（$\omega^\alpha=\alpha$ 的不动点），即
$$\varepsilon_{\alpha+1} = \min\{\beta>\varepsilon_\alpha : \omega^\beta=\beta\}.$$
继续取不动点得 $\zeta$-数（$\varepsilon$ 的不动点）、$\eta$-数（$\zeta$ 的不动点）……

## 3. 二元 Veblen 函数 $\varphi(\alpha,\beta)$

**定义**：
- $\varphi(0,\beta) = \omega^\beta$
- $\varphi(\alpha+1,\beta) =$ 第 $\beta$ 个 $\varphi(\alpha,\cdot)$ 的不动点（从 0 计）
- 极限 $\alpha$：$\varphi(\alpha,\beta) =$ 所有 $\varphi(\alpha'<\alpha,\cdot)$ 公共不动点的第 $\beta$ 个

特殊取值：
- $\varphi(1,0)=\varepsilon_0$，$\varphi(2,0)=\zeta_0$，$\varphi(3,0)=\eta_0$
- 二元 Veblen 极限 $\Gamma_0=\varphi(1,0,0) = \min\{\alpha : \varphi(\alpha,0)=\alpha\}$（FSO）

## 4. 多元 Veblen 函数

将 $\varphi$ 扩展到任意有限元：
$$\varphi(\alpha_n,\dots,\alpha_1,\alpha_0).$$
规则：从最右侧非零位向左操作；若位 $i$ 为后继 $\alpha_i+1$，则 $\varphi(\dots,\alpha_i+1,\dots,\beta)$ 为"将位 $i$ 固定为 $\alpha_i$、右侧位作为变量"所得函数的第 $\beta$ 个公共不动点。

里程碑：
- $\Gamma_0 = \varphi(1,0,0)$
- $\varphi(1,0,0,0)=$ AO
- $\varphi(1,\underbrace{0,\dots,0}_{n})$ 序列的极限 $=$ SVO

## 5. 序元 Veblen 函数

允许下标为有限位置但位置可超限。记 $\varphi(1@\alpha)$ 表示在第 $\alpha$ 位放 1 其余为 0。
- $\varphi(1@\omega) = $ SVO
- $\varphi(1@(1,0))$ 是 SVO 的层次极限，称作 LVO

## 6. 扩展序元 Veblen（梅天狸规则）

进一步将位置坐标本身允许为序数对、嵌套结构。极限为
$$\mathrm{LVO}=\varphi(1@(1,0)).$$
更进一步达到 BHO 之前的递归极限。

## 7. 弱 Veblen 函数 $\phi$

定义为不取"公共不动点"的弱化版本（仅取上一层的不动点序列）。$\phi$ 与标准 $\varphi$ 在二元情形等价，但在多元/序元情形偏弱。两者在 BHO 之前可建立对照表（见例子库）。

## 8. 与相邻记号的强度对应

| Veblen 形式 | 强度（OCF） |
| --- | --- |
| $\varphi(1,0)$ | $\psi(0)$ |
| $\Gamma_0=\varphi(1,0,0)$ | $\psi(\Omega^\Omega)$ |
| AO $=\varphi(1,0,0,0)$ | $\psi(\Omega^{\Omega^2})$ |
| SVO $=\varphi(1@\omega)$ | $\psi(\Omega^{\Omega^\omega})$ |
| LVO $=\varphi(1@(1,0))$ | $\psi(\Omega^{\Omega^\Omega})$ |
| BHO | $\psi(\varepsilon_{\Omega+1})$ |

## 9. 不动点理论关键链条

$$\omega^\alpha \to \varepsilon \to \zeta \to \eta \to \cdots \to \Gamma \to \mathrm{AO} \to \mathrm{SVO} \to \mathrm{LVO} \to \mathrm{BHO}.$$
每一步都是"对前层函数取对角不动点"。
