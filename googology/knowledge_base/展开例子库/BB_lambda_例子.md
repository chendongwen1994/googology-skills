# $BB_\lambda$ 函数 例子

## 定义

利用二进制 λ 演算编码 (BLE) 定义的非递归大数函数。

**de Bruijn 指标**：将 λ 项写成 $M, N, \ldots := n \mid MN \mid \lambda M$，其中 $n$ 是变量在第 $n$ 个外层 $\lambda$ 处绑定。例：
- $\lambda x.\lambda y.x = \lambda\lambda 2$
- $\lambda x.\lambda y.\lambda z.xz(yz) = \lambda\lambda\lambda\, 31(21)$

**二进制编码**：
- $\mathrm{blc}(\mathrm{Var}(n)) = 1^n 0$
- $\mathrm{blc}(\lambda T) = 00\,\mathrm{blc}(T)$
- $\mathrm{blc}(TU) = 01\,\mathrm{blc}(T)\mathrm{blc}(U)$

例：$\lambda fx.f(fx) = \lambda\lambda(2(21))$ 编码为 `0000011100111010` (16 比特)。

**$BB_\lambda(n)$**：所有 $n$ 比特合法二进制 λ 表达式所能输出的最大数（无合法表达式则 0）。

## 低值表

| $n$ | $BB_\lambda(n)$ |
|-----|------------------|
| 1–3 | 0 |
| 4   | 4 |
| 5   | 0 |
| 6   | 6 |
| 7–20| $n$ |
| 21  | 22 |
| 22  | 24 |
| 23  | 26 |
| 24  | 30 |
| 25  | 42 |
| 26  | 52 |
| 27  | 44 |
| 28  | 58 |
| 29  | 223 |
| 30  | 160 |
| 31  | 267 |
| 32  | 298 |
| 33  | 1812 |
| 34  | $5\cdot 2^{2^{2^2}}+6 = 327\,686$ |
| 35  | $5\cdot 3^{3^3}+6 = 38\,127\,987\,424\,941$ |
| 36  | $5\cdot 2^{2^{2^3}}+6 \approx 5.79\times 10^{76}$ |
| 37  | $BB_\lambda(35)+2$ |

## 关键里程碑

| $n$ | 下界 |
|-----|------|
| 38  | $> 10^{10^4}$ |
| 39  | $> 10^{10^{12}}$ |
| 40  | $> 10\uparrow\uparrow\uparrow 16$ |
| 43  | $> 2\uparrow\uparrow\uparrow 2\uparrow\uparrow\uparrow 2\uparrow\uparrow 8$ |
| 49  | $> f_{\omega+1}(2\uparrow\uparrow 6 \cdot 2) > G_{64}$（葛立恒数） |
| 111 | $> f_{\varepsilon_0+1}(4)$ |
| 404 | $> f_{\mathrm{PTO}(Z_2)+1}(4)$ |
| 1850| $> $ Loader's Number |

## 著名表达式

**7 字节超越葛立恒数**：
$$(\lambda 11)(\lambda 1(1(\lambda\lambda 12(\lambda\lambda 2(21))))).$$

**49 字节达到 BO（Buchholz 序数）级别**：
$$\lambda\lambda(\lambda 11)(\lambda\lambda 1(\lambda\lambda\lambda 6(55)(4)(\lambda 11)\cdots)).$$

## 与递归记号的对比

- 与 $\Sigma(n)$ 类似，$BB_\lambda$ 增长率为 $\omega_1^{CK}$
- 但 $BB_\lambda$ 在**比特尺度**上比 $\Sigma$ 更紧凑：49 比特达葛立恒数 vs. $\Sigma(7)$ 才超过 $2\uparrow^{11}\cdots$
- 由于 λ 演算与 Turing 机等价，存在常数 $c$ 使 $\Sigma(n) \le BB_\lambda(cn)$ 与 $BB_\lambda(n)\le \Sigma(cn)$ 同时成立（互模拟）

## 与 Loader 函数

Loader 数（约 $4.7\times 10^{1370}$ 个递归层级）借助类型化 λ 演算和强归一化，是已知最大可显式给出的递归大数；$BB_\lambda(1850)$ 已超之，体现非递归大数的强势。
