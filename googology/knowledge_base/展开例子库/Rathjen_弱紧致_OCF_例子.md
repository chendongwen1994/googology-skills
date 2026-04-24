# Rathjen 弱紧致 OCF 例子

## 1. 设置

设 $K$ = 第一个弱紧致基数（= $\Pi^1_1$-不可描述）。引入 $\chi$ 函数序列：

$$\chi^\xi_n(\alpha) := \text{对应 } \Pi_n\text{-反射的折叠}$$

并引入 $\Psi$ 与 $\psi$：

$$\psi_\pi(\alpha)$$ 在每个反射点 $\pi$ 处折叠。

## 2. 关键值

- $\psi_\Omega(\chi^{\varepsilon_{K+1}}(0)) \approx \mathrm{PTO}(\mathrm{KP} + \Pi_3\text{-Refl})$；
- 嵌套 $\chi^\xi_n$ 对应 $\Pi_n$-反射；
- 弱紧致 $K$ 提供"所有 $\Pi^1_1$ 反射"的内点。

## 3. 与大基数对应

- 集合论：$K$ 弱紧致 ⇔ $\Pi^1_1$-不可描述；
- OCF：$\chi^\xi_n$ 编码 $\Pi^1_1$ 反射深度 $\xi$，可达 $\Pi_n$-反射 PTO。

## 4. 限制

仅处理 $\Pi^1_1$ 反射；更高 $\Pi^m_n$ 需 Stegert / Arai 框架。

## 5. χ 函数的递归终止条件（基于 PDF §16.16 Rathjen 弱紧致 OCF，定义 16.34）

### 5.1 基础闭包 $C(\alpha,\beta)$（PDF 公式 16.208）

$$C(\alpha,\beta) := \beta \cup \{0,K\} \text{ 在以下运算下的闭包}: +,\ (\xi\eta\mapsto\varphi_\xi\eta),\ (\xi\mapsto\Omega_\xi)_{\xi<K},\ (\xi\mapsto\Xi(\xi))_{\xi<\alpha},\ (\xi\pi\delta\mapsto\Psi^\xi_\pi(\delta))_{\xi\leq\delta<\alpha}$$

### 5.2 $\chi^\xi_n$ 的四类递归条件

记 $\chi^\xi_n$ 为对应 $\Pi_n$-反射的折叠（在 PDF 中以 $\Xi/\Psi$ 形式呈现，PDF 公式 16.209–16.210）：

- **基础情形 $\xi=0$**：$\chi^0_n(\alpha) = \Omega_{1+\alpha}$，对应 $M^0 = K \cap \mathrm{Lim}$；
- **后继 $\xi+1$**：$\chi^{\xi+1}_n(\alpha) = $ 在 $K$ 中第一个 $\Pi_n$-反射 $\chi^\xi_n$-不动点 $> \sup\{\chi^\xi_n(\beta) : \beta < \alpha\}$，对应

$$\pi \in M^\xi \iff C(\xi,\pi)\cap K = \pi \land (\forall\eta\in C(\xi,\pi)\cap\xi)(M^\eta \text{ 在 }\pi\text{ 中平稳}) \land \xi\in C(\xi,\pi)$$

- **极限 $\xi$**：$\chi^\xi_n(\alpha) = \sup_{\eta<\xi}\chi^\eta_n(\alpha)$，并要求 $\xi \in C(\xi,K)$ 以保持良基；
- **终止条件**：递归在 $\xi < \varepsilon_{K+1}$ 范围内由 $C(\alpha,\pi)$ 闭包归纳良基；当 $\xi \geq \varepsilon_{K+1}$ 时 $\chi$ 不再展开，相应坍缩值落入 $\psi_\Omega = \Psi^0_\Omega$ 范围。

### 5.3 与 $\Pi_n$ 反射对应

弱紧 $K$ 是 $\Pi^1_1$-不可描述，由此 $M^\xi$ 在 $\pi$ 中平稳条件自动给出 $\Pi_n$-反射的内点结构；嵌套 $\chi^\xi_n$ 编码 $\Pi^1_1$-反射深度 $\xi$，最终 $\psi_\Omega(\chi^{\varepsilon_{K+1}}(0)) \approx \mathrm{PTO}(\mathrm{KP}+\Pi_3\text{-Refl})$。

- **基础情形**：$\chi^0_n(\alpha)=\Omega_{1+\alpha}$（取相应的不可达层）；
- **后继**：$\chi^{\xi+1}_n(\alpha)=$ 在 $K$ 中第一个 $\Pi_n$-反射 $\chi^\xi_n$-不动点 $>\sup\{\chi^\xi_n(\beta):\beta<\alpha\}$；
- **极限 $\xi$**：$\chi^\xi_n(\alpha)=\sup_{\eta<\xi}\chi^\eta_n(\alpha)$，并要求 $\xi\in C(\xi,K)$ 以保持良基；
- **终止条件**：递归在 $\xi<\varepsilon_{K+1}$ 范围内由 $C(\alpha,\pi)$ 闭包归纳良基；当 $\xi\geq\varepsilon_{K+1}$ 时 $\chi$ 不再展开，相应坍缩值落入 $\psi_\Omega$ 范围。
