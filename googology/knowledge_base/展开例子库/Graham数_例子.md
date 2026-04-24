# Graham 数 例子

## 定义

Ronald Graham (1971) 在 Graham–Rothschild Ramsey 定理论文中给出的上界，由 Martin Gardner 在 1977 年《Scientific American》普及。

设
$$g_1 = 3 \uparrow\uparrow\uparrow\uparrow 3, \quad g_{n+1} = 3 \uparrow^{g_n} 3$$

则 **Graham 数** $G = g_{64}$。

## 大小

- $g_1 = 3\uparrow^4 3$ 已远超可观测宇宙的所有事件总数。
- $g_2 = 3\uparrow^{g_1} 3$ 的箭头数本身就是 $g_1$。
- $G_{64}$ 没有合理的指数塔表示。

## 末位数字

利用 $3^k$ 模 $10^m$ 的周期性（Euler 定理）可计算 Graham 数末若干位：
- 末位 = 7
- 末 10 位 ≈ ...2464195387
- 末 500 位已被算出。

## 增长率

- $g_n$ 整体 $\approx f_{\omega+1}(n)$ 在 FGH 中。
- $G_{64} \approx f_{\omega+1}(64)$。
- 比 Conway $3\to 3\to 64\to 2$ 略小。

## 历史地位

- 1980 年《吉尼斯世界纪录》记为"严肃数学证明中出现过的最大数"；
- 是公众认知度最高的"大数"代表；
- 后续被 TREE(3)、SCG(3)、SSCG(3) 远远超越，但 Graham 数仍是入门标志。

## 与主线记号关系

| 表达 | 备注 |
|---|---|
| $G_{64}$ | Graham 原文 |
| $3\to 3\to 64\to 2$ | Conway 链近似 |
| $f_{\omega+1}(64)$ | FGH |
| Moser 数 | $\ll G_{64}$ |
| TREE(3) | $\ggg G_{64}$ |

## 现代估计

实际 Graham–Rothschild 定理的最优上界已被改进到 $2\uparrow\uparrow\uparrow 6$ 以内（Lavrov–Mitchell 等），Graham 数本身只是历史记录。
