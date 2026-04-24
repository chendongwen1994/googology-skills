# Arai Π11 反射 OCF 例子

## 1. 目标

处理 $\mathrm{KPi} + \forall \alpha \exists \kappa\, L_\kappa \prec_1 L_{\kappa+\alpha}$
（"$\Pi^1_1$ 反射"，即 $\Sigma_1$-初等子模型迭代存在）。

## 2. 设置

引入 $\Xi$ = 反射基数项，$H$ = 辅助超穷高度参数。

折叠：$\Psi^\varepsilon_H(\Xi)$ 给出上界。

## 3. PTO 上界

$$\mathrm{PTO}(\mathrm{KPi} + \forall \alpha\,\exists \kappa\, L_\kappa \prec_1 L_{\kappa+\alpha}) \leq \Psi^{\varepsilon_{H^{\Xi+1}}}_{\ldots}$$

## 4. 与 Rathjen 弱紧致比较

- Rathjen 处理 $\Pi^1_1$-不可描述（弱紧致）；
- Arai 这里处理"$\Sigma_1$-初等子模型族"，等价但表达方式不同。

## 5. 关键技术细节

**核心序数函数 $\tilde\theta_b(\xi)$**（[88,90]）：在 $K = \omega^{S+N}$ 上定义二元 Veblen $\phi_b(\xi)$，$\tilde\phi_b(\xi) := \phi_b(\Lambda \cdot \xi)$，$\Lambda < K$ 为某 $\varepsilon$-数。$\tilde\theta_b(\xi)$ 通过对 $b$ 递归。

**Mahlo 度作为有限函数** $f: \Lambda \to \Gamma(\Lambda)$，$\mathrm{supp}(f) \subset \phi_\Lambda(0)$ 有限。关系 $f <_c \xi$ 通过对 $|\{d \in \mathrm{supp}(f): d > c\}|$ 归纳定义。

**Mahlo 类**：$\pi \in Mh^a_c(\xi) \iff \{a,c,\xi\}\subset\mathcal{H}_a(\pi)$ 且 $\forall f<_c \xi\,\forall g$ 满足条件 $\Rightarrow \pi \in M(Mh^a_0(g_c * f^c))$。

**折叠**：$\psi^f_\pi(a) := \min(\{\pi\} \cup \{\kappa \in Mh^a_0(f) \cap \pi : \mathcal{H}_a(\kappa)\cap\pi \subset \kappa,\ \{\pi,a\}\cup SC(f)\subset\mathcal{H}_a(\kappa)\})$。

**强度**：$\mathrm{PTO}(\mathrm{KPi} + \forall\alpha\exists\kappa\,L_\kappa \prec_1 L_{\kappa+\alpha}) \le \Psi^{\varepsilon_{\Xi+1}}_H$。
