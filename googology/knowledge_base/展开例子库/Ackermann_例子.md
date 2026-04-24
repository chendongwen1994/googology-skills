# Ackermann 函数 例子

## 定义

Wilhelm Ackermann (1928) 提出，原为反驳"所有可计算函数皆 primitive recursive"的反例。常用 Péter–Robinson 简化形式：

$$A(m,n) = \begin{cases} n+1 & m = 0 \\ A(m-1, 1) & m > 0,\ n = 0 \\ A(m-1, A(m, n-1)) & m > 0,\ n > 0 \end{cases}$$

## 例子

- $A(0,n) = n+1$
- $A(1,n) = n+2$
- $A(2,n) = 2n+3$
- $A(3,n) = 2^{n+3} - 3$
- $A(4,n) = 2\uparrow\uparrow(n+3) - 3$
- $A(4,2) = 2^{2^{65536}} - 3$（已远超 googolplex）
- $A(m,n) \approx 2\uparrow^{m-2}(n+3) - 3$

## 增长率

$A(n,n)$ 的增长率：
- 不属于任何 primitive recursive 函数；
- 在 FGH 中 $\approx f_\omega(n)$；
- 但比每一个 $f_k$（$k<\omega$）都最终大。

## 历史地位

- 第一个公开的"非 primitive recursive 但 total recursive"函数；
- 是序数分析中 $\omega$ 这一极限序数对应"层级"的标志；
- Hilbert 曾提出超指数函数概念，Ackermann 给出递归简化版本；
- 后被 Péter、Robinson 重写成两参数形式。

## 与主线记号关系

| 函数 | FGH 等价 |
|---|---|
| Sudan $F_n$ | $\le f_3$ |
| Ackermann $A(n,n)$ | $f_\omega(n)$ |
| Knuth $\uparrow^k$ 当 $k$ 变化 | $f_{k+1}$~$f_\omega$ |
| Conway 链 3 元 | $f_\omega$ |

Ackermann 是 FGH 的"$\omega$ 标准基准"，所有声称"超出 primitive recursive"的函数都至少要达到此级。

## 应用

- 计算理论中作为递归函数复杂度上界；
- 不交集合并 (union-find) 数据结构的反 Ackermann 函数 $\alpha(n)$（增长极慢，$\le 4$ 在所有现实输入上）；
- Ramsey 理论中 Graham 数证明用其变种构造。
