# Arai Mahlo 反射序数图 例子

## 1. 思路

把 Rathjen Mahlo OCF 改写为"序数图"：
- 节点带 Mahlo 度；
- 边表示反射依赖；
- 比较等价于 OCF 项序但更几何化。

## 2. 强度

PTO(KPM)，与 Rathjen Mahlo OCF 等价。

## 3. 优势

- 切割消除可在图论操作中可视化；
- 适合机器证明辅助。

## 4. 系统 $O(\mu)$ 的形式定义

符号集 $\Sigma = \{0,\Omega,\mu,\phi,+,d\}$；$\Omega = \omega^{CK}_1$；$\mu$ 为第一个递归 Mahlo 序数。分类 $R \subset SC \subset P \subset O(\mu)$。

**项构造**：
- $0 \in O(\mu)$，$\Omega,\mu \in R$；
- 加法 $\alpha_0+\cdots+\alpha_n \in O(\mu)$（$\alpha_i \in P$ 递降）；
- Veblen $\phi\alpha\beta \in P$（$\alpha,\beta < \mu$，$\beta=\phi\alpha_0\beta_0 \Rightarrow \alpha_0 \le \alpha$）；
- $\alpha > \mu \Rightarrow \omega^\alpha := \phi 0\alpha$；
- $\sigma \in R \setminus \{\mu\} \Rightarrow d_\sigma\alpha \in SC \cap D_\sigma$；$d_\mu\alpha \in R \cap D_\mu$。

**子系统 $O_d(\mu)$**：$d_\sigma\alpha$ 满足 $B_{>\sigma}(\{\sigma,\alpha\}) < \alpha$。

**强度**：$\mathrm{PTO}(\mathrm{KPM}) = |(O_d(\mu)|_\Omega, <)| = |(O(\mu)|_\Omega, <)|$。
