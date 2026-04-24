# Towsner Π12-CA0 OCF 例子

## 1. 目标

给出 $\Pi^1_2\text{-CA}_0$ 一致性的有限组合证明 + OCF。

## 2. 关键技术

- 引入"稳定段"序列 $S_n$：模仿 Rathjen 稳定基数 $\mathbb{S}$；
- $\psi^S_n$ 折叠族；
- 关键引理："局部稳定" + 切割消除替代品（infinitary deduction with stable cuts）。

## 3. 极限

约对应 Rathjen 的稳定 OCF 上界，在 $\Pi^1_2\text{-CA}_0$ 之内可达。

## 4. 与 Rathjen 稳定 OCF 对偶

- 集合论侧：$\mathbb{S}$ 稳定基数 → $\Psi^\alpha_{\mathbb{S}}$；
- 组合侧：伪稳定 $S_n$ → 同强度的 $\psi^S_n$；
- 两者诱导相同的 PTO。

## 5. 稳定切割消除的具体参数化

Towsner $\Pi^1_2\text{-CA}_0$ OCF 借助"稳定基数 $\mathbb S$"做切割消除：
- **参数 $(\alpha,n,X)$**：$\alpha$ 为切割秩、$n$ 为反射层、$X$ 为见证集（$\Sigma^1_2$-公式实例）；
- **稳定性条件**：$\mathbb S$ 满足 $\Sigma_n$-稳定，即 $L_{\mathbb S}\prec_{\Sigma_n}L_{\mathbb S^+}$，对每个 $n<\omega$ 有 $\mathbb S_n\leq\mathbb S$；
- **折叠 $\psi^n_{\mathbb S}$**：递归在 $\mathbb S_n$ 上做坍缩，$\psi^n_{\mathbb S}(\alpha)=\min\{\beta:C^n(\alpha,\beta)\cap\mathbb S_n\subseteq\beta\}$；
- **切割消除步骤**：对每个 $\Pi^1_2$-切割，用 $\mathbb S$ 上的稳定性 lift 到 $\Sigma^1_2$-反射，再用 $\psi^n_{\mathbb S}$ 坍缩到 $\Omega$；
- **强度**：与 Rathjen 稳定 OCF 等价，PTO $=\Pi^1_2\text{-CA}_0$；Towsner 用半形式系统给出"几何"证明。
