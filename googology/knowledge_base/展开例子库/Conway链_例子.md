# Conway 链式箭头记号 例子

## 定义

John Conway (1976) 提出：
- 单元素：$a = a$；
- 二元：$a \to b = a^b$；
- 三元：$a \to b \to c = a\uparrow^c b$（Knuth $c$ 重箭头）；
- 一般递推：
$$X \to Y \to (n+1) = X \to (X \to (X\to \cdots \to Y) \to n) \to n$$
其中右侧括号内嵌套 $Y$ 次。
- $X \to Y \to 1 = X \to Y$。

## 经典例子

- $3 \to 3 \to 3 = 3\uparrow\uparrow\uparrow 3 = \text{tritri}$；
- $3 \to 3 \to 4 = 3\uparrow\uparrow\uparrow\uparrow 3$（Graham 数 $G_1$）；
- $3 \to 3 \to 64 \to 2 \approx G_{64}$（Conway 形式逼近 Graham 数）；
- $3 \to 3 \to 3 \to 3$ 已经远超 Graham 数。

## 增长率

- 三元链 $a\to b\to c$：FGH 中 $\approx f_{\omega}(c)$ 量级。
- 四元链 $a\to b\to c\to d$：$\approx f_{\omega+1}$。
- $n$ 元链 $\approx f_{\omega+n-3}$。
- Conway 链整体极限 $\approx f_{\omega^2}$。

## 历史地位

- 是 Knuth 上箭头之后第一个高度紧凑的"线性"扩展记号。
- 在 1980s–1990s 是表达 Graham 级别大数的标准工具。
- 增长率有限（仅到 $\omega^2$），后被 BEAF、SAN 等数阵记号超越。

## 与主线记号关系

| Conway 链元数 | FGH | 类比 |
|---|---|---|
| 3 元 | $f_\omega$ | Knuth $\uparrow^c$ |
| 4 元 | $f_{\omega+1}$ | Moser, Graham |
| n 元 | $f_{\omega+n-3}$ | — |
| 扩展链 (Bowers) | $f_{\omega^2}$+ | 二维数阵起点 |

## 局限

- 难以自然地把 $\omega^2$ 之后的序数嵌入"链"结构；
- 后续工作：Peter Hurford 的 Extended Conway Chains、Bowers 数阵。
