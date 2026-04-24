# Rathjen Mahlo OCF 例子

## 1. 设置

设 $M$ = 最小 Mahlo 基数项。引入辅助函数 $\Xi$ 与 $\psi$ 族：

$$\Xi(\alpha) := \text{在 } M \text{ 中挑选一个正则 } \pi \text{ s.t. } C(\alpha, \pi) \cap M \subseteq \pi$$

$$\psi_\pi(\alpha) := \min\{\beta < \pi : C(\alpha, \beta) \cap \pi \subseteq \beta\}$$

## 2. 关键值

- $\Xi(0)$ = 第一个"反射不可达"；
- $\psi_\Omega(\Xi(\varepsilon_{M+1})) = \mathrm{PTO}(\mathrm{KPM})$。

## 3. 与集合论对应

- KPM 公理：每个 $\Sigma_2$ 函数 $f: \mathrm{Ord} \to \mathrm{Ord}$ 有一个不可达不动点；
- OCF 侧：$\Xi$ 给出对每个层 $\alpha$ 的不可达不动点。

## 4. 切割消除

通过 $\mathrm{KPM}_\infty$（无穷推导）+ $\Xi$ 折叠，消去切割得到 $\psi_\Omega(\Xi(\varepsilon_{M+1}))$ 的 $\Pi_2$ 序数界。

## 5. 反射规则与折叠步骤（基于 PDF §16.15 Rathjen 的 Mahlo OCF）

### 5.1 简化版 $\psi$ / $\chi$ 递归（PDF 公式 16.195–16.202）

PDF §16.15 给出了 Rathjen Mahlo OCF 的简化形式（限 $\pi$ 为不可数正则）：

$$B_0(\alpha,\beta) := \beta \cup \{0, M\}$$

$$B_{n+1}(\alpha,\beta) := \{\gamma+\delta,\ \varphi_\gamma(\delta),\ \chi_\mu(\delta) : \gamma,\delta,\mu \in B_n(\alpha,\beta) \land \mu < \alpha\}$$

$$B(\alpha,\beta) := \bigcup_{n<\omega} B_n(\alpha,\beta)$$

$$\chi_\alpha := \mathrm{enum}\bigl(\mathrm{cl}\bigl(\{\pi : B(\alpha,\pi) \cap M \subseteq \pi \land \alpha \in B(\alpha,\pi)\}\bigr)\bigr)$$

$$C_0(\alpha,\beta) := \beta \cup \{0,M\},\quad C_{n+1}(\alpha,\beta) := \{\gamma+\delta,\varphi_\gamma(\delta),\chi_\gamma(\delta),\psi_\pi(\mu)\}$$

$$\psi_\pi(\alpha) := \min\{\beta : C(\alpha,\beta) \cap \pi \subseteq \beta \land \alpha \in C(\alpha,\beta)\}$$

### 5.2 大 $\Psi$ 与 $\Xi$ 折叠（PDF 公式 16.208–16.210，定义 16.34）

设 $M^0 = K \cap \mathrm{Lim}$；对 $\alpha > 0$：

$$M^\alpha = \{\pi < K : C(\alpha,\pi)\cap K = \pi \land (\forall \xi \in C(\alpha,\pi)\cap\alpha)(M^\xi \text{ 在 } \pi \text{ 中平稳}) \land \alpha \in C(\alpha,\pi)\}$$

$$\Xi(\alpha) = \min(M^\alpha \cup \{K\})$$

$$\Psi^\xi_\pi(\alpha) = \min\bigl(\{\rho \in M^\xi \cap \pi : C(\alpha,\rho)\cap\pi = \rho \land \pi,\alpha \in C(\alpha,\rho)\} \cup \{\pi\}\bigr)$$

### 5.3 Σ₂-反射规则与三步切割消除

- **反射规则（KPM 内）**：对 $\Sigma_2$ 公式 $\varphi$，若 $\mathrm{KPM}\vdash \forall x\,\varphi(x)$，则存在不可达 $\pi < M$ 使 $L_\pi \models \forall x\,\varphi(x)$，对应 $\Xi$ 在 $M^\alpha$ 中选取 $\pi$。
- **折叠三步**：(1) $\mathrm{KPM}_\infty$ 中以 $\Xi$-反射规则替换 $M$-反射推导分支；(2) 自上而下消去 $\mathrm{rk}\geq\Omega$ 切割公式，每次降阶用 $\psi_\pi$ 把 $\Omega$-层公式坍缩到 $\pi < M$；(3) 最终切割消除得 $\Pi_2$ 序数 $\psi_\Omega(\Xi(\varepsilon_{M+1}))$。
- **关键引理**：若 $\alpha \in C(\alpha,\pi)$ 且 $\pi = \Xi(\alpha)$，则 $\psi_\pi(\alpha)$ 良定义且 $< \pi$。
- **PTO 推导**：$\mathrm{PTO}(\mathrm{KPM}) = \psi_\Omega(\Xi(\varepsilon_{M+1}))$。

- **反射规则（KPM 内）**：对每个 $\Sigma_2$-公式 $\varphi(x)$，若 $\mathrm{KPM}\vdash\forall x\,\varphi(x)$，则存在不可达 $\pi<M$ 使得 $L_\pi\models\forall x\,\varphi(x)$；这正是 $\Xi$ 函数选取 $\pi$ 的语义对应。
- **折叠步骤**：(1) 在 $\mathrm{KPM}_\infty$ 中用 $\Xi$-反射规则替换 $M$-反射推导分支；(2) 自上而下消去 $\mathrm{rk}\geq\Omega$ 切割公式，每次降阶用 $\psi_\pi$ 把 $\Omega$-层公式坍缩到 $\pi<M$；(3) 最终切割消除得到 $\Pi_2$ 序数 $\psi_\Omega(\Xi(\varepsilon_{M+1}))$。
- 关键引理：若 $\alpha\in C(\alpha,\pi)$ 且 $\pi=\Xi(\alpha)$，则 $\psi_\pi(\alpha)$ 良定义且 $<\pi$。
