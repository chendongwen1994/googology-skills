# SCG 与 SSCG 函数 例子

## SCG(n)：Subcubic Graph

SCG(n) 为最长有限简单图序列 G_0, G_1, ..., 满足：每顶点度数 ≤ 3，|G_i| ≤ i + n + 顶点数限制，且 G_i 不为 G_j (j>i) 的图子式（minor）。

## SSCG(n)：简单 SCG（不含环和重边）

### 已知值

- SCG(0) = 6
- SSCG(0) = 2
- SSCG(1) = 5
- SSCG(2) ≈ 10^{3.58 × 10^28}
- SSCG(3) ≥ TREE^{TREE(3)}(3)（远超 TREE(3)）

### 增长率

SCG, SSCG ~ 介于 ψ(Ω_ω) 与 ψ(Ω_ω^ω) 之间；独立于 Π¹₁-CA0。

### 关键

基于 Robertson-Seymour 图子式定理（图族在 minor 下良拟序）。
