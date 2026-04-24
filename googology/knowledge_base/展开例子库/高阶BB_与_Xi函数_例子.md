# 高阶 Busy Beaver $\Sigma_m(n)$ 与 $\Xi$ 函数 例子

## 1. 高阶 Busy Beaver $\Sigma_m(n)$

### 神谕机层次

**预言机（神谕机）**：在普通 Turing 机基础上配备一个"神谕"，可以在一步内回答某个不可计算谓词。

- **1 阶 Turing 机** = 标准 Turing 机
- **2 阶 Turing 机** = 配备能解 1 阶停机问题的预言机
- **$m$ 阶 Turing 机** = 能解所有 $k<m$ 阶停机问题

### 定义

$\Sigma_m(n)$：所有停机的 $n$ 状态 $m$ 阶 Turing 机所能扫过的最多格子数。

### 增长率

$$\Sigma_m(n) \sim \omega_m^{CK},\quad \Sigma_\omega(n) \sim \omega_\omega^{CK}.$$

更高阶推广可达 $\omega_{\omega_1^{CK}}^{CK}$ 等。

### 直观

- $\Sigma_2$ 不仅能枚举所有递归函数（被 $\Sigma_1$ 函数限制），还能从 $\omega_1^{CK}$ 起做"递归运算"
- 故 $\Sigma_2(n)$ 远超过任何 Turing 可计算的对 $\Sigma$ 的递归构造（如 $\Sigma\circ\Sigma\circ\cdots$）

### Betti 数函数的应用

对有限表示群 $G$，第 $n$ 个 Betti 数 $b_n(G)$ 与 $\Sigma_3$ 同强度：
$$b_k(N) \sim \Sigma_3(N) \sim \omega_3^{CK}.$$

进一步定义 $c(N)$ 为有限表示长度 $\le N$ 群中"无穷 Betti 数索引数"的最大值，则
$$c(N) \sim \Sigma_5(N) \sim \omega_5^{CK}.$$

这说明纯拓扑/代数对象的 Betti 序列计算等价于神谕机停机问题。

## 2. $\Xi$ 函数（Goucher）

### SKI 演算

组合逻辑的 SKI 子系统：项是包含 $S, K, I$ 三种叶子的二叉树，左结合。$\beta$ 约化规则：
$$Ix \Rightarrow x,\quad Kxy \Rightarrow x,\quad Sxyz \Rightarrow xz(yz).$$

仅 SKI 演算与 Turing 机等价。

### 加入 $\Omega$ 算符

$\Omega xyz$ 的化简取决于 $x$ 是否 $\beta$-化为 $I$：
- 若 $x \Rightarrow^* I$，则 $\Omega xyz \Rightarrow y$
- 否则 $\Omega xyz \Rightarrow z$

即 $\Omega$ 是 SKI 演算的停机判别器。这使 SKI$\Omega$ 演算成为非递归系统。

### $\Xi(n)$ 定义

$\Xi(n)$ = 长度 $n$ 个组合子的 SKI$\Omega$ 表达式中，$\beta$-化能到达的最大有限输出长度。自相矛盾表达式（询问自身停机）忽略。

### 低值表

| $n$ | $\Xi(n)$ | 最优表达式 |
|-----|----------|-----------|
| 1   | 1        | $S$ |
| 2   | 2        | $S(S)$ |
| 3   | 3        | $S(SS)$ |
| 4   | 4        | $S(SSS)$ |
| 5   | 6        | $SSS(SI)$ |
| 6   | 17       | $SSS(SI)S$ |
| 7   | 51       | $SSS(SI)S\Omega$ |
| 8   | $\ge 137$  | $SSK(S(SS\Omega))S$ |
| 9   | $\ge 519$  | $SSI((S(SS)S)S)K$ |
| 10  | $\ge 1041$ | $SSI((S(SS)S)S)KS$ |
| 11  | $\ge 2085$ | $SSI((S(SS)S)S)KKS$ |
| 12  | $\ge 4173$ | $SSI((S(SS)S)S)KKKS$ |

通项下界：$\Xi(n) > 261 \cdot 2^{n-8} - 3$（$n\ge 9$）。

### 关键里程碑

| $n$  | 下界 |
|------|------|
| 16   | $>f_3(2)$ |
| 21   | $>f_4(2)$ |
| 25   | $>f_{\omega+1}(2)$ |
| 30   | $>f_{\omega+2}(2) > G_{64}$ |
| 38   | $>f_{\omega^2+1}(2)$ |
| 56   | $>f_{\omega^\omega+1}(2)$ |
| 117  | $>f_{\omega^{\omega^\omega}+1}(2)$ |
| 2120 | $>f_{\varepsilon_0}(5)$ |
| 2123 | $>f_{\varepsilon_0+1}(3)$ |
| 2171 | $>f_{\omega^{\varepsilon_0+1}+1}(3)$ |

### 增长率：非递归 Veblen $\varphi^{CK}$

$\varphi^{CK}$ 函数定义模仿 Veblen 函数，但用 $\omega_\alpha^{CK}$ 作底：
$$\varphi(\alpha)^{CK} = \omega_\alpha^{CK}.$$

并对多元情形归纳：
$$\varphi(0,\#)^{CK} = \varphi(\#)^{CK},$$
$$\varphi(\#,\alpha,\$)^{CK}[n] = \varphi(\#,\alpha[n],\$)^{CK},\ldots$$

**$\Xi$ 增长率**：
$$\Xi(n) \sim \varphi(1,0)^{CK}.$$

### 推广

引入 $\Omega'$ 解 SKI$\Omega$ 体系停机问题，得到 $\Xi_2$，类似高阶 BB；可继续推广到 $\Xi_m$、$\Xi_\omega$ 等。
