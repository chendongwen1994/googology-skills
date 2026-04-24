# 忙碌海狸 (Busy Beaver, BB) 函数 例子

## 定义

由 Tibor Radó 于 1962 年提出。考虑 $n$ 状态、2 色（0/1）的标准 Turing 机族，输入为全空白纸带：

- $\Sigma(n)$（或 $BB(n)$）：所有停机机器中纸带上写出 1 的最大个数
- $S(n)$：最大停机步数
- $\mathrm{space}(n)$：最大扫过格子数

由于停机问题不可判定，$\Sigma, S$ 均为**不可计算函数**，增长率 $\sim \omega_1^{CK}$。

## 已知精确值

| $n$ | $\Sigma(n)$ | $S(n)$ | $\mathrm{space}(n)$ |
|-----|-------------|--------|---------------------|
| 1   | 1           | 1      | 1                   |
| 2   | 4           | 6      | 4                   |
| 3   | 6           | 21     | 7                   |
| 4   | 13          | 107    | 16                  |
| 5   | 4098        | 47 176 870 | 12 289          |

$\Sigma(2,4)$（4 色 2 状态）：$S(2,4)=3\,932\,964$。

## 已知下界

$$\Sigma(6) > 2 \uparrow\uparrow\uparrow 5,\quad \Sigma(7) > 2\uparrow^{11} 2 \uparrow^{11} 3.$$

更细节：6 状态最强候选机的运行步数估计达 $\sim 10\uparrow\uparrow 11\,010\,000$。

## 关键 Turing 机示例

**$\Sigma(2)=4$ 的机器**（6 步停机，输出 `00111100`）：
```
        0       1
A    1 R B   1 L B
B    1 L A   1 R H
```

**$\Sigma(5)=4098$ 的机器**（运行 47 176 870 步）：
```
        0       1
A    1 R B   1 L C
B    1 R C   1 R B
C    1 R D   0 L E
D    1 L A   1 L D
E    1 R H   0 L A
```

其行为类似 Collatz 映射。设状态 $g(n) = 0^\infty \overline{<}A\, 1^n\, 0^\infty$，则：
- $g(3n) \xrightarrow{5n^2+19n+15} g(5n+6)$
- $g(3n+1) \xrightarrow{5n^2+25n+27} g(5n+9)$
- $g(3n+2) \xrightarrow{6n+12} 0^\infty 1Z>01001^{n+1}10^\infty$（停机）

从 $g(0)$ 出发，依次到达 $g(6)\to g(16)\to g(34)\to\cdots\to g(12284)$ 后停机。

## 与递归记号的对比

- 任意快速增长层次中的 $f_\alpha$（$\alpha$ 递归序数）从某个 $n_0$ 起被 $\Sigma$ 超越
- $\Sigma$ 增长率严格超越所有递归序数 $\omega_\alpha$（$\alpha < \omega_1^{CK}$）
- 但**不**直接等于"对角化"：尝试通过 $\omega_1^{CK}$ 的基本列定义 $f_{\omega_1^{CK}}$ 的话，结果依赖枚举，未必能逼近 BB

## 5 状态 BB 的解决（2024）

由社区项目 **Coq-BB5**（mxdys 等）在 Coq 中机器验证。挑战在于排除所有不停机机器：
- 大多数用 NGramCPS、CTL 等通用判别器
- 13 台 Skelet "零散机"（Skelet #1, #10, #17, #26 等）需个别处理
- Skelet #1：5 状态双 Fibonacci 计数器
- Skelet #17：管理整数列表 $(10)^{n_1}1\cdots 1(10)^{n_k}$，仅在 $n_1=n_2=0$ 且 $n_3,\ldots,n_k$ 全偶时停机（不会发生）

## 历史价值

BB 是非递归大数研究的基石；它给出最自然的"超越所有可计算函数"的具体构造，并衔接了停机问题、计算复杂性与序数分析。
