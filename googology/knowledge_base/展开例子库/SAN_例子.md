# 强数阵记号 (SAN, Strong Array Notation) 例子

## 定义

Hyp cos (Wojowu / 中国大数社群) 在 BEAF 基础上重新形式化的数阵记号，给出严格基本列定义，是目前 BEAF 路线中最严密的版本。

### 一阶 SAN

$$s(n,a,b,c,\ldots)$$

规则类似 BEAF，但所有规约规则有显式形式定义：
1. 末项 1：$s(n,a,\ldots,1) = s(n,a,\ldots)$；
2. 第二项为 1：$s(n,1,b,c,\ldots) = n$；
3. 一般情形：$s(n,a,b,c,\ldots) = s(n, s(n,a-1,b,c,\ldots), b-1, c, \ldots)$。

### 高阶 separator

- $\{1\}$、$\{2\}$、…、$\{\{1\}\}$、$\{\{1,2\}\}$ 多层 separator；
- 引入"L-记号" $L_\alpha$ 用于编码很大的 separator；
- 双脚标 $s_{a,b}(...)$ 用于 collapsing。

## 增长率

| SAN 层级 | FGH |
|---|---|
| 一维 $s(n,a,b,c)$ | $f_\omega$ |
| 多维 $\{k\}$ separator | $f_{\omega^k}$~$f_{\omega^\omega}$ |
| $\{\{1\}\}$ | $f_{\varepsilon_0}$ |
| 多层 $\{\{...\}\}$ | $f_{\Gamma_0}$~$f_{\text{LVO}}$ |
| 完整 SAN | 估计 $\ge \psi(\Omega_\omega)$，部分版本声称达 BHO+ |

## 历史地位

- 是 Bowers BEAF 的"严谨化继承者"；
- 配合 Hyp cos 的 R 函数，覆盖了 BEAF 之后的"形式化大数"区间；
- 中文大数社群的核心记号工具。

## 与主线关系

- SAN 一维 $\equiv$ BEAF 一维 $\equiv$ Conway 链；
- SAN 多维 $\equiv$ Veblen / 低层 OCF；
- SAN+R $\equiv$ Buchholz $\psi$ 函数及其扩展。

## 局限

- 高阶 separator 的良序性证明尚未完全公开；
- 与 Taranovsky 记号、山脉记号的精确对照仍在讨论。
