# Towsner Π11-CA0 OCF 例子

## 1. 背景

Towsner 给出 $\Pi^1_1\text{-CA}_0$ 一致性的**纯组合 / 无切割消除**证明，附带一个 OCF。
关键创新：用"伪谱 (pseudo-spectrum)"代替不可数基数 $\Omega$。

## 2. 构造

- 引入有限层级 $\{T_n\}$ 模拟 $\Omega_n$ 序列；
- $\psi^T_n(\alpha)$ 折叠 $T_n$ 之下；
- 极限同 Buchholz $\psi$ 给出 $\psi(\varepsilon_{\Omega_\omega+1})$。

## 3. 意义

- 提供集合论之外的"算术内"证明 $\Pi^1_1\text{-CA}_0$ 一致；
- 为后续 $\Pi^1_2\text{-CA}_0$ OCF 铺垫方法。

## 5. Towsner Π11-CA0 OCF 具体定义

**定义 16.13（项与多态符号）**：定义序数项 $OT^{\mathrm{poly}}_{\Omega_\omega}$ 与特殊子集 $H$：
- 若 $\{\alpha_0,\dots,\alpha_{n-1}\}$ 是来自 $OT^{\mathrm{poly}}_{\Omega_\omega}$ 且属于 $H$ 的有限多重集合且 $n \ne 1$，则 $\#\{\alpha_0,\dots,\alpha_{n-1}\} \in OT^{\mathrm{poly}}_{\Omega_\omega}$。
- 若 $\alpha \in OT^{\mathrm{poly}}_{\Omega_\omega}$，则 $\omega^\alpha \in H$。
- 对每个整数 $J \le 0$，$\Omega(J) \in H$。
- 对任意 $\alpha$，$\vartheta\alpha \in H$。

$\mathrm{SC}$ 定义为不形如 $\omega^\alpha$ 的所有 $H$ 中序数项。

**定义 16.14（FC≤J 关键系数）**：

$$
FC^{\le J}(\#\{\alpha_i\}) = \bigcup_i FC^{\le J}(\alpha_i),\quad FC^{\le J}(\omega^\alpha) = FC^{\le J}(\alpha),
$$

$$
FC^{\le J}(\Omega(J')) = \begin{cases} \{J'-J\} & J' \le J \\ \emptyset & J' > J \end{cases},\quad FC^{\le J}(\vartheta\alpha) = FC^{\le J-1}\alpha.
$$

并定义 $\overline{FC}^{\le J}(\alpha) = \sup FC^{\le J}(\alpha)$，$\sup \emptyset = -\infty$。

**定义 16.15（多态平移 α≤J±n）**：

$$
\#\{\alpha_i\}^{\le J}_{\pm n} = \#\{(\alpha_i)^{\le J}_{\pm n}\},\quad (\omega^\alpha)^{\le J}_{\pm n} = \omega^{\alpha\pm n},
$$

$$
\Omega(J')^{\le J}_{\pm n} = \begin{cases} \Omega(J' \pm n) & J' \le J \\ \Omega(J') & J' > J \end{cases},\quad (\vartheta\alpha)^{\le J}_{\pm n} = \vartheta(\alpha^{\le J-1}_{\pm n}).
$$

**定义 16.16（K<J 临界子集）**：

$$
K^{<J}\#\{\alpha_i\} = \bigcup_i K^{<J}\alpha_i,\quad K^{<J}\omega^\alpha = K^{<J}\alpha,
$$

$$
K^{<J}\Omega(J') = \begin{cases} \{\Omega(J'-(J-1))\} & J' < J \\ \emptyset & J' \ge J \end{cases},
$$

$$
K^{<J}\vartheta\alpha = \begin{cases} (\vartheta\alpha)^{\le 0}_{+(1-J)} & \overline{FC}^{\le 0}(\vartheta\alpha) < J \\ K^{<J-1}\alpha & \overline{FC}^{\le 0}(\vartheta\alpha) \ge J \end{cases}.
$$

**定义 16.17（序关系 α < β）**：分情况：
- 若 $\beta \in H$：$\beta < \#\{\alpha_i\} \iff \exists i:\beta \le \alpha_i$；$\#\{\alpha_i\} < \beta \iff \forall i:\alpha_i < \beta$。
- 若 $\beta \in \mathrm{SC}$：$\beta < \omega^\alpha \iff \beta < \alpha$；$\omega^\alpha < \beta \iff \alpha \le \beta$。
- $\#\{\alpha_i\} < \#\{\beta_j\}$ 当且仅当存在 $\beta_{j_0} \in \{\beta_j\}\setminus\{\alpha_i\}$ 使得对所有 $\alpha_i \in \{\alpha_i\}\setminus\{\beta_j\}$ 都有 $\alpha_i < \beta_{j_0}$。
- $\omega^\alpha < \omega^\beta \iff \alpha < \beta$。
- $\Omega(J) < \Omega(J') \iff J < J'$。
- $\Omega(J) < \vartheta\alpha$ 当且仅当存在 $\beta \in K^{<0}\alpha$ 使 $\Omega(J) \le \beta$。
- $\vartheta\alpha < \Omega(J)$ 当且仅当对所有 $\beta \in K^{<0}\alpha$ 都有 $\beta < \Omega(J)$。
- $\vartheta\alpha < \vartheta\beta$ 当且仅当：（i）$\alpha < \beta$ 且对所有 $\gamma \in K^{<0}\alpha$ 有 $\gamma < \vartheta\beta$；或（ii）$\beta < \alpha$ 且存在 $\gamma \in K^{<0}\beta$ 使 $\vartheta\alpha \le \gamma$。

**强度**：$\psi_{\Omega_1}(\Omega_\omega^{\mathrm{poly}}) = \mathrm{PTO}(\Pi^1_1\text{-CA}_0)$。

Towsner 在 2005 年构造的 OCF 用于 $\Pi^1_1\text{-CA}_0$ 切割消除：
- **基数序列**：$\Omega_n$（$n<\omega$，对应 $\Pi^1_1$-反射层级）；
- **闭包 $C_n(\alpha,\beta)$**：由 $\{0,\Omega_0,\ldots,\Omega_n\}\cup\beta$ 在 $+,\varphi,\psi_{\Omega_k}$（$k\leq n$）下闭合；
- **折叠 $\psi_{\Omega_{n+1}}(\alpha)$**：$=\min\{\beta<\Omega_{n+1}:C_n(\alpha,\beta)\cap\Omega_{n+1}\subseteq\beta\land\alpha\in C_n(\alpha,\beta)\}$；
- **特点**：Towsner 用半形式系统（semi-formal）+ "结构归纳" 替代 Buchholz $\Omega_n$-规则，给出更直接的可计算性证明；
- **强度**：PTO $=\psi_{\Omega_1}(\varepsilon_{\Omega_\omega+1})=$ Bachmann-Howard 上的 $\Pi^1_1\text{-CA}_0$ 序数（Buchholz 1992 结果的重新证明）。
