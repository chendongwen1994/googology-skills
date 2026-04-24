# 第七部分 非递归大数（精简版）

本部分讨论增长率超越所有递归序数、达到非递归序数层次的大数函数。

## 篇章结构

- [可计算性理论](可计算性理论.md)
  - 原始递归 / 一般递归 / λ 演算 / Turing 机的等价性
  - 停机问题、Turing 度、Turing 跳跃 $\emptyset^{(n)}$
  - Kleene's $\mathcal{O}$ 与 Church-Kleene 序数 $\omega_1^{CK}$
  - 算术层次 $\Sigma_n / \Pi_n / \Delta_n$

- [不可计算数](不可计算数.md)
  - 大数高尔夫 $C(n) \sim \omega_1^{CK}$
  - Busy Beaver $\Sigma(n), S(n)$ 与 BB(5) 的解决
  - $BB_\lambda$ 函数（基于二进制 λ 演算编码）
  - $TR(T,n)$（理论 $T$ 中可证停机的最长步数）
  - Friedman 的不可计算函数族（$\gamma(\mathbb{Z},n), \Theta(k,r)$, 1TS）
  - Betti 数函数（$\sim \omega_3^{CK}, \omega_5^{CK}$）
  - 高阶 Busy Beaver $\Sigma_m(n) \sim \omega_m^{CK}$
  - $\Xi$ 函数（基于 SKI+$\Omega$ 演算，$\sim \varphi(1,0)^{CK}$）
  - 无限时间 Turing 机 (ITTM)，序数 $\lambda < \zeta < \Sigma$
  - 各种超 Turing 机（预言机、Zeno 机、BSM、模糊机等）

- [不可定义数](不可定义数.md)
  - Rayo 函数：一阶集合论可命名性
  - 不可定义数的形式化方法（基础理论 / 语言 / 公理体系）
  - 大数花园数 (LNG)：扩展 ZF 加一元函数符号 $U$
  - DaVinci 数：使用元理论嵌入递归理论塔

## 增长率层次（脉络）

$$
\text{递归函数} \prec C(n), \Sigma(n), BB_\lambda \sim \omega_1^{CK}
\prec \Xi(n) \sim \varphi(1,0)^{CK}
\prec \Sigma_2 \sim \omega_2^{CK} \prec \cdots
\prec \text{ITTM} \prec \text{Rayo} \prec \text{LNG} \prec \text{DaVinci}.
$$

注：$\omega_1^{CK}$ 严格说应为容许序数；非递归大数研究中常用 $\omega_\alpha^{CK}$ 标记非递归函数增长率。
