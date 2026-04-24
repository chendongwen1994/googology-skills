# Weiermann θ 例子

## 1. 思路

Weiermann 提出多个简化的 $\theta$ 变体，目标是教学与"组合数学应用"：
- 用于分析 Friedman 的 $\mathrm{tree}(n)$、Goodstein、Kruskal 等定理；
- 在计算机辅助下产生具体数值上界。

## 2. 关键值

- $\theta(\Omega^\omega)$ = SVO，对应 Kruskal 树定理在 ATR0 不可证；
- $\theta(\Omega^{\Omega^\omega})$ ≈ Friedman $\mathrm{TREE}(n)$ 增长率。

## 3. 与"慢增长 vs 快增长"

Weiermann 证明：在合适的"基本序列"下，$\theta$ 的 Hardy 层级 $H_\theta$ 与 $f_\theta$ 给出相同的极限，但其下方的具体函数差异巨大；
小数 $\Rightarrow$ 慢增长收敛于 $\theta$。

## 5. 形式细节（PDF §16.8，定义 16.12）

**定义 16.12（Weiermann 的 ϑ）**：

$$C_0(\alpha, \beta) = \beta \cup \{0, \Omega\},$$

$$C_{n+1}(\alpha, \beta) = \{\gamma + \delta,\ \omega^\gamma,\ \vartheta(\eta) \mid \gamma, \delta, \eta \in C_n(\alpha, \beta);\ \eta < \alpha\},$$

$$C(\alpha, \beta) = \bigcup_{n < \omega} C_n(\alpha, \beta),$$

$$\vartheta(\alpha) = \min\{\beta < \Omega \mid C(\alpha, \beta) \cap \Omega \subseteq \beta \land \alpha \in C(\alpha, \beta)\}.$$

**直观说明**：$C(\alpha, \beta)$ 是从下列元素出发可构造的所有序数的集合：

1. 零、$\Omega$、所有小于 $\beta$ 的序数；
2. 加法的有限应用、$\kappa \mapsto \omega^\kappa$、$\kappa \mapsto \vartheta(\kappa)$（后者仅在 $\vartheta(\kappa)$ 已定义时适用）；
3. $\vartheta(\alpha)$ 是最小的序数 $\beta$ 使 $\alpha \in C(\alpha, \beta)$ 且 $\beta$ 大于 $C(\alpha, \beta)$ 中所有可数序数。

Rathjen 与 Weiermann 指出 $\vartheta(\alpha)$ 对所有 $\alpha < \varepsilon_{\Omega+1}$ 有定义。

### 对应序数记号 $OT(\vartheta)$ 与 slow-growing 控制函数 $G_\vartheta$

伴随 $\vartheta$ 的递归记号系统通过同时归纳定义 $OT(\vartheta)$ 和复杂度度量 $G_\vartheta$：

$$0, \Omega \in OT(\vartheta), \tag{16.104}$$

$$G_\vartheta 0 := G_\vartheta \Omega := 0, \tag{16.105}$$

$$\alpha =_{NF} \omega^\beta + \delta \land \beta, \delta \in OT(\vartheta) \Rightarrow \alpha \in OT(\vartheta), \tag{16.106}$$

$$G_\vartheta \alpha := \max\{G_\vartheta \beta, G_\vartheta \delta\} + 1, \tag{16.107}$$

$$\alpha = \vartheta \alpha_1 \land \alpha_1 \in OT(\vartheta) \Rightarrow \vartheta \alpha_1 \in OT(\vartheta), \tag{16.108}$$

$$G_\vartheta \alpha := G_\vartheta \alpha_1 + 1. \tag{16.109}$$

$G_\vartheta : OT(\vartheta) \to \mathbb{N}$ 给出每个标准形项的“语法深度”，是 slow-growing hierarchy 在该记号上的具体实现，可用于在 PRA 中定义比较算法、判定标准形并控制 $f_\alpha$ / $H_\alpha$ 的增长。
