# 弱 Veblen 函数 $\phi$ 例子（与 $\varphi$ 对照）

> 出处：第二部分 / Veblen函数。弱 Veblen $\phi$ 在不动点构造中只取"上一层不动点序列"，不取"前层公共不动点"，故在序元层与扩展层弱于标准 $\varphi$。

## 二元层（一致）

| $\phi$ | $\varphi$ | 序数 |
| --- | --- | --- |
| $\phi(0,\beta)$ | $\varphi(0,\beta)$ | $\omega^\beta$ |
| $\phi(1,0)$ | $\varphi(1,0)$ | $\varepsilon_0$ |
| $\phi(2,0)$ | $\varphi(2,0)$ | $\zeta_0$ |
| $\phi(\omega,0)$ | $\varphi(\omega,0)$ | HCO |

## 多元层（一致直至 SVO）

| $\phi$ | $\varphi$ | 序数 |
| --- | --- | --- |
| $\phi(1,0,0)$ | $\varphi(1,0,0)$ | $\Gamma_0$ |
| $\phi(1,0,0,0)$ | $\varphi(1,0,0,0)$ | AO |
| $\phi(1@\omega)$ | $\varphi(1@\omega)$ | SVO |

## 序元/扩展层（弱化开始体现）

| $\phi$（弱） | $\varphi$（标准） | 备注 |
| --- | --- | --- |
| $\phi(1@(0,1))$ | $\varphi(1@(0,1))$ | 一致 |
| 弱形式难以直接表达 LVO | $\varphi(1@(1,0)) = $ LVO | 弱形式需通过额外迭代逼近 |

弱 Veblen 的意义在于历史动机：早期文献多用单纯"枚举不动点"而不取"公共不动点"，这两种风格对照可帮助理解多元 Veblen 究竟"强"在何处——强在"公共"二字。

## 至 BHO 的强度对应表

| 序数 | 弱 $\phi$ 表达 | 标准 $\varphi$ 表达 | OCF |
| --- | --- | --- | --- |
| $\varepsilon_0$ | $\phi(1,0)$ | $\varphi(1,0)$ | $\psi(0)$ |
| $\Gamma_0$ | $\phi(1,0,0)$ | $\varphi(1,0,0)$ | $\psi(\Omega^\Omega)$ |
| AO | $\phi(1,0,0,0)$ | $\varphi(1,0,0,0)$ | $\psi(\Omega^{\Omega^2})$ |
| SVO | $\phi(1@\omega)$ | $\varphi(1@\omega)$ | $\psi(\Omega^{\Omega^\omega})$ |
| LVO | （需逼近） | $\varphi(1@(1,0))$ | $\psi(\Omega^{\Omega^\Omega})$ |
| BHO | （不可直接表达） | （需 OCF） | $\psi(\varepsilon_{\Omega+1})$ |

## 弱 Veblen 精确扩展定义

### 基本规则

弱 Veblen 函数 $arphi$（用小写 $arphi$ 与标准 $\phi$ 区分；本文档前文为对照便利已颠倒符号）由如下规则确定（PDF §4.7 式 4.460）：

$$arphi(S, lpha+1) = arphi(S, lpha) + 1$$

其余规则与标准 Veblen 函数相同。即把“最后一位 +1 对应取不动点的下一项”改为“最后一位 +1 对应序数值 +1”。这一进位规则构造了 $lpha \mapsto lpha + 1$ 的映射，无不动点，因此可以在取极限后直接重复作用。

### 与标准 Veblen 函数的对应

弱 $arphi$ 与标准 $\phi$ 满足如下递推对应（PDF §4.7 式 4.462-4.580 节录）：

| 弱 $arphi$ | 标准 $\phi$ |
|---|---|
| $arphi(0)$ | $\phi(0)$ |
| $arphi(arphi(0))$ | $\phi(0) \cdot 2$ |
| $arphi(1, 0)$ | $\phi(1)$ |
| $arphi(1, 1)$ | $\phi(1) + 1$ |
| $arphi(1, arphi(1, 0))$ | $\phi(1) \cdot 2$ |
| $arphi(2, 0)$ | $\phi(2)$ |
| $arphi(2, arphi(2, 0))$ | $\phi(2) \cdot 2$ |
| $arphi(arphi(1, 0), 0)$ | $\phi(\phi(1))$ |
| $arphi(arphi(arphi(1, 0), 0), 0)$ | $\phi(\phi(\phi(1)))$ |
| $arphi(1, 0, 0)$ | $\phi(1, 0)$ |
| $arphi(1, 1, 0)$ | $\phi(1, 0) \cdot \phi(1)$ |
| $arphi(1, arphi(1, 0, 0), 0)$ | $\phi(1, 0)^2$ |
| $arphi(2, 0, 0)$ | $\phi(1, 1)$ |
| $arphi(arphi(1, 0), 0, 0)$ | $\phi(1, \phi(1))$ |
| $arphi(arphi(1, 0, 0), 0, 0)$ | $\phi(1, \phi(1, 0))$ |
| $arphi(1, 0, 0, 0)$ | $\phi(2, 0)$ |
| $arphi(1, 0, 0, 0, 0)$ | $\phi(3, 0)$ |
| $arphi(1, 0, 0, 0, 0, 0)$ | $\phi(4, 0)$ |
| $arphi(1@arphi(1, 0))$ | $\phi(\phi(1), 0)$ |
| $arphi(2@arphi(1, 0))$ | $\phi(\phi(1), 1)$ |
| $arphi(1@arphi(2, 0))$ | $\phi(\phi(2), 0)$ |
| $arphi(1@arphi(1, 0, 0))$ | $\phi(\phi(1, 0), 0)$ |
| $arphi(1@(1, 0))$ | $\phi(1, 0, 0)$ |

注意层数对应：弱 Veblen 三元 $arphi(1,0,0) = \phi(1)$（标准 Veblen 二元）；弱 Veblen 四元 $arphi(1,0,0,0) = \phi(2,0)$；弱 Veblen 序元的极限 $arphi(1@(1,0)) = \phi(1,0,0)$ 才到达标准 Veblen 三元。**弱化使每一层级落后一阶**。

### 至 BHO 的强度对应

| 序数 | 弱 $arphi$ 表达 | 标准 $\phi$ 表达 | OCF |
|---|---|---|---|
| $arepsilon_0$ | $arphi(1, 0)$ | $\phi(1, 0)$ | $\psi(0)$ |
| $\Gamma_0$ | $arphi(1, 0, 0)$ | $\phi(1, 0, 0)$ | $\psi(\Omega^\Omega)$ |
| AO | $arphi(1, 0, 0, 0)$ | $\phi(1, 0, 0, 0)$ | $\psi(\Omega^{\Omega^2})$ |
| SVO | $arphi(1@\omega)$ | $\phi(1@\omega)$ | $\psi(\Omega^{\Omega^\omega})$ |
| LVO | （需迭代逼近） | $\phi(1@(1, 0))$ | $\psi(\Omega^{\Omega^\Omega})$ |
| BHO | （不可直接表达） | （需 OCF） | $\psi(arepsilon_{\Omega+1})$ |

### 备注

- 弱 Veblen 函数主要历史动机来自早期文献（Schütte、Bachmann、Feferman 早期工作），即“枚举不动点”而**不取公共不动点**，与“取公共不动点”的标准 Veblen 形成对照。
- 在反射表达式与投影表达式（$\Pi_n$-反射 OCF、Stegert OCF）中会用到弱 Veblen 风格的结构。
- 不同文献对弱 Veblen 函数的精确扩展定义略有差异，本表以 PDF §4.7 给出的“取上一层不动点序列、不取公共不动点”的最常见弱化为准。详细推导见 PDF §4.7 式 4.460-4.580。
