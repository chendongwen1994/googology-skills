# BEAF (Bowers Exploding Array Function) 例子

## 定义

Jonathan Bowers 1980s 起设计的"数阵"记号，把 Conway 链推广到任意维度结构。

### 一维数列

- $\{a\} = a$
- $\{a,b\} = a^b$
- $\{a,b,c\} = a\uparrow^c b$
- $\{a,b,c,d,\ldots\}$：自左起逐位升级。

主要规则（"prime block"）：
1. 末项为 1 可去掉。
2. 第二项为 1 时 $\{a,1,c,d,\ldots\} = a$。
3. 否则 $\{a,b,c,d,\ldots\} = \{a, \{a,b-1,c,d,\ldots\}, c-1, d,\ldots\}$。

### 多维 / 阵阵 / Climbing

- $\{a,b\,(1)\,c\}$：在第二个"轴"上展开；
- $\{a,b\,(2)\,c\}$、$(3)$、…：更高维；
- $\{a,b\,(1,2)\,c\}$：开始进入"阵阵 (tetrational arrays)"；
- 之后是 pentational、hexational 数阵，直至 BEAF 末日 ("Doomsday")。

## 经典命名

- **Tritri** = $\{3,3,3\} = 3\uparrow\uparrow\uparrow 3$；
- **Goggol** = $\{10,100,2\}$；
- **Gaggol / Geegol / Gigangol** 系列；
- **Tridecal** = $\{10,10,10,10,10,10,10,10,10,10\}$（10 个 10）；
- **Throotrigol、Goppatoth** 等多维例子；
- **Meameamealokkapoowa oompa**：BEAF 中"末日"附近最大命名数（严谨度争议较大）。

## 增长率

| BEAF 层级 | FGH |
|---|---|
| 一维数列 $\{a,b,c\}$ | $f_\omega$ |
| 一维 $n$ 元 | $f_{\omega+n-3}$ |
| 二维 $(1)$-数阵 | $f_{\omega^2}$ |
| 多维数阵 | $f_{\omega^\omega}$ |
| 阵阵 (tetrational) | $f_{\varepsilon_0}$ 附近 |
| Pentational+ | $f_{\zeta_0}$~$f_{\Gamma_0}$ |
| Legions / Doomsday | 严谨定义到 $f_{\Gamma_0}$ 之前；之后多被认为 ill-defined |

## 历史地位

- BEAF 是 2000s 业余大数学最具影响力的体系；
- 推动了之后 SAN（Hyp cos）、Bird 数阵的形式化；
- BEAF 在 tetrational arrays 之后没有完全严格定义，现代研究多以 SAN 替代。

## 与主线记号关系

- 一维 BEAF $\equiv$ Conway 链。
- 多维 BEAF $\equiv$ Veblen 函数低层。
- BEAF 严格部分 $\equiv$ 直至 $\Gamma_0$ 的 Veblen / collapsing 系统。
