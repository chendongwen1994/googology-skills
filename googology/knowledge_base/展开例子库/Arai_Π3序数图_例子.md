# Arai Π3 反射序数图 例子

## 1. 思路

为 $\mathrm{KP} + \Pi_3\text{-Refl}$ 给出图记号。

## 2. 关键

- 节点带 $\Pi_3$-反射模板；
- 嵌套深度对应 $\Pi_3$ 的量词嵌套（$\forall\exists\forall$）。

## 3. 强度

PTO(KP+Π3-Refl)，与 Rathjen 弱紧致 OCF 在 Π3 范围内的子片段等价。

## 4. 系统 $O^*(\Pi_3)$ / $O(\Pi_3)$ 的形式定义

符号 $\{0,\Omega,\pi,\phi,+,d\}$；$\pi$ 为第一个 $\Pi_3$-反射序数。分类 $\{\pi\} \cup D^Q \subseteq R \subset SC \subset P$。

**核心创新**：每个 $\rho = d^v_\sigma\alpha \in D^Q$ 携带 level $st(\rho) = v$，使坍缩函数可被迭代：
- $st(\Omega)=1$，$st(\pi)=\varepsilon_{\pi+1}$；
- 若 $\alpha,v \in O^*(\Pi_3)$，$v>0$，$\sigma \in R\setminus\{\Omega\}$，则 $\rho = d^v_\sigma\alpha \in D^Q_\sigma$，$b(\rho)=\alpha$，$c(\rho)=\{\alpha,v\}$。

**子系统 $O(\Pi_3)$**：$d^v_\sigma\alpha$ 进入条件 $v = st(\rho) < st(\sigma)$，$K_\pi st(\rho) < \rho$，$st(\rho) \le b^*_{\ge\sigma}(\rho)$。

**子系统 $O_d(\Pi_3)$**：进一步 $B_{>\sigma}(\{\sigma\}\cup c(\rho)) < b(\rho)$，且 $\sigma=\pi \Rightarrow st(\rho) \le b(\rho)$。

**强度**：$\mathrm{PTO}(\mathrm{KP}\Pi_3) = |O_d(\Pi_3)|_\Omega| = |O(\Pi_3)|_\Omega|$。
