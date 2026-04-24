# Rathjen 稳定 OCF 例子

## 1. 设置

设 $\mathbb{S}$ = 稳定序数（即 $L_\sigma \prec_{\Sigma_1} L$）。引入 $\Psi^a_{\mathbb{S}}$ 折叠族：

$$\Psi^a_{\mathbb{S}}(\pi) := \min\{\kappa < \pi : C^a(\kappa) \cap \pi \subseteq \kappa, \kappa \text{ 模拟 } \mathbb{S}\}$$

## 2. 关键值

PTO 对应 $\Pi^1_2\text{-CA}$ 下界、$\mathrm{KP} + \mathbb{S}$（"存在稳定序数"）。

## 3. 与 $\Pi^1_2$-CA 对偶

- $\Sigma_1$-elementary 子模型迭代 ↔ $\Psi^a_{\mathbb{S}}$ 折叠；
- 稳定基数提供 $\Pi^1_2$ 概括所需的"反射全谱"。

## 4. 极限

不能在 KP+稳定中证明的最小递归序数 = $\Psi^{\varepsilon_{\mathbb{S}+1}}_{\mathbb{S}}(0)$（约略）。

## 5. 稳定 OCF 的 Mostowski 坍缩条件

Rathjen 稳定 OCF 引入 $\mathbb S$ = "稳定基数" 类常元：
- **稳定性**：$\mathbb S$ 满足 $L_{\mathbb S}\prec_{\Sigma_1}L_{\mathbb S^+}$，即 $\mathbb S$ 是 $\Sigma_1$-稳定基数；
- **闭包 $C(\alpha,\zeta)$**：递归由 $\{0,\mathbb S\}\cup\zeta$ 加 $+,\varphi,\psi$ 闭合；要求 $\alpha\in C(\alpha,\Psi^\alpha(\mathbb S))$；
- **Mostowski 坍缩条件**：折叠 $\Psi^\alpha_{\mathbb S}(\xi)=\min\{\eta:C(\alpha,\eta)\cap\mathbb S\subseteq\eta\land\xi\in C(\alpha,\eta)\}$；存在性由 $\Sigma_1$-稳定性保证（在 $L_{\mathbb S^+}$ 中找到证人，再坍缩到 $L_{\mathbb S}$）；
- **递归良基**：$\xi<\Gamma(\mathbb S)$ 时 $\Psi^\alpha$ 良定义，超出则停止；
- **强度**：$\mathrm{PTO}(\Pi^1_2\text{-CA}_0)=\psi_\Omega(\Psi^{\varepsilon_{\mathbb S+1}}(\mathbb S))$（Rathjen 2005 主结果）。
