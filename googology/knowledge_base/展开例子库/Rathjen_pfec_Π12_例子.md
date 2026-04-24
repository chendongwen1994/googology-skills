# Rathjen pfec Π12-概括 OCF 例子

## 1. 名称

**pfec** = projectively first-order elementarily comprehending（投影一阶初等概括）。

## 2. 目标

完整处理 $\Pi^1_2\text{-CA}_0$，即所有 $\Pi^1_2$ 公式都允许概括。

## 3. 关键技术

- 引入嵌套实例族
$$X = (\pi; \rho - P_n; \lambda - P_0; X'; \beta)$$
其中 $P_n$ 编码反射深度，$X'$ 是子实例，$\beta$ 是底层级；
- $M^\alpha_X$：$X$ 的 Mahlo 集（$\Sigma_1$-初等坍缩对的集合）；
- $\Psi^\alpha_X$：相应折叠函数。

## 4. 嵌套范式

实例 $X$ 通过 13 类子结构（类似 Stegert 1.x-13.x）递归生成。每个子结构对应：
- 极限 $\bar\rho$ vs 后继 $\bar\rho = \rho_0+1$ vs $\bar\rho = \bar\kappa$；
- 反射模式定义域 $(0,\omega)$ vs $[\Xi, I)$；
- 常值 vs 函数式反射模式。

## 5. 强度

$$\mathrm{PTO}(\Pi^1_2\text{-CA}_0) \leq \Psi^{\ldots}_{\ldots}$$
首次给出该系统的精确 OCF 上界（Rathjen 2018 左右）。

## 6. 与稳定 OCF 比较

- 稳定 OCF：单一 $\mathbb{S}$，结构相对简单；
- pfec OCF：嵌套实例可达更高 $\Pi^1_2$ 强度，需"投影一阶初等概括"层级。

## 7. 13.x 类分支条件统一表达

各 13 类子结构 $X^{(k)}\,(k=1,\ldots,13)$ 的统一框架：

$$X^{(k)}=(\pi^{(k)};\,\rho^{(k)}\!-\!P_n^{(k)};\,\lambda^{(k)}\!-\!P_0^{(k)};\,X^{(k)\prime};\,\beta^{(k)})$$

分支条件按三轴笛卡尔积划分：
- **轴 A（$\bar\rho$ 形态）**：极限 / 后继 $\rho_0+1$ / 等于底层 $\bar\kappa$；
- **轴 B（反射模式定义域）**：$(0,\omega)$（有限阶）/ $[\Xi,I)$（不可达上）；
- **轴 C（反射模式形态）**：常值 $P_n=c$ / 函数式 $P_n=f(\xi)$。

13 类是这 $3\times2\times2=12$ 组合再加一个"基类"$X^{(0)}=\emptyset$。每类对应一条 $\Psi^\alpha_X$ 折叠递归方程，用以处理 $\Pi^1_2$-CA$_0$ 中相应的 $\Sigma^1_2$-反射实例。
