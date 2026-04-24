# Steinhaus–Moser 多边形记号 例子

## 定义

Hugo Steinhaus 提出（1950s），Leo Moser 扩展：
- $n$ 在三角形中：$\triangle n = n^n$。
- $n$ 在正方形中：$\square n = $ "$n$ 嵌在 $n$ 个三角形中"。
- 一般地，$n$ 在 $(k+1)$-边形中 = "$n$ 嵌在 $n$ 个 $k$-边形中"。

## 标志数

- **Mega** = $\bigcirc 2$（$2$ 在圆中，等价于 $2$ 在正方形中）= $\square 2 = \triangle\triangle 2 = \triangle 4 = 4^4 = 256$，再 $\triangle$ 256 次。
  - 实际值约 $10^{10^{...^{616}}}$（指数塔高约 257）。
- **Megiston** = $\bigcirc 10$。
- **Moser 数 (Moser)** = $2$ 在 mega 边数的多边形里 = $\text{polygon}_{\text{Mega}}(2)$。

## 增长率

- $\triangle n \approx f_2(n)$；
- $\square n \approx f_3(n)$；
- $k$-边形 $\approx f_{k}(n)$；
- Moser $\approx f_{\omega+1}(\text{Mega})$ 量级，但仍 $\ll G_{64}$（Graham 数）。

## 历史地位

- 第一个广为人知、真正"大于指数塔"的几何记号。
- 启发了后续 Conway 链、Bowers 数阵、Knuth 箭头记号。
- 在 FGH 中位于 $\omega+1$ 附近，是从"超运算"过渡到"序数 FGH"的标志性记号。

## 与主线关系

| 记号 | FGH 等价 |
|---|---|
| $n^n$ | $f_2$ |
| Knuth $\uparrow\uparrow$ | $f_3$ |
| $k$-边形 | $f_{k-1}$ |
| Moser | $f_{\omega+1}$ 量级 |
| Graham $G_{64}$ | $f_{\omega+1}(64)$ 量级 |

Moser 是构造紧凑、但增长率仍受限于"线性序数迭代"的典型例子。
