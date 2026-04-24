# 无限时间 Turing 机 (ITTM) 例子

## 起源：Zeno 机

最简单的超时间模型：第 $k$ 步耗时 $1/2^k$ 秒，故第 $\omega$ 步在 1 秒时完成。可在 1 秒内解决标准 Turing 机的停机问题。

## ITTM 的形式定义

**结构**：3 条单面、2 色、可数无穷长纸带（输入/暂存/输出）+ 1 个读写头 + 状态集 $Q$，含三个特殊状态：
- $q_0$：初始状态
- $q_H$：停机状态
- $q_L$：极限状态

**转换规则** $\delta:(Q\setminus\{q_H\})\times \{0,1\}^3 \to Q\times \{0,1\}^3 \times \{L,R\}$。

**极限步规则**：在可数极限序数 $\alpha$ 处：
- 每格符号设为 $\limsup_{\beta<\alpha} \tau_\beta(\cdot)$（即"过去无穷次出现 1"则置 1）
- 头部回到最左端
- 状态置为 $q_L$

**输出**：
- **输出**：停机时输出纸带内容（若停机）
- **最终输出**：若不停但输出纸带从某点起不再变化
- **意外输出**：任何瞬态磁带状态

## 关键序数

按定义为对应集合的上确界：

| 符号 | 含义 |
|------|------|
| $\lambda$ | 所有可写序数（停机时输出 $\alpha$）的上确界 |
| $\gamma$ | 所有可计时序数（机器在 $\alpha$ 时停机） |
| $\zeta$ | 所有最终可写序数 |
| $\Sigma$ | 所有意外可写序数 |

**核心定理**：
$$\omega_1^{CK} \ll \lambda = \gamma < \zeta < \Sigma.$$

**$\zeta$ 的特征**：最小 $\Sigma_2$-扩展序数，即最小 $\alpha$ 使存在 $\beta$ 满足 $L_\alpha \prec_{\Sigma_2} L_\beta$。$\Sigma$ 是最小 $\alpha$ 使 $L_\zeta \prec_{\Sigma_2} L_\alpha$。

## 序数编码方案

为让 ITTM 读写序数，将可数序数表示为 $\omega$-比特串：

1. `1000...` 编码 $0$
2. 若 $S$ 编码 $\alpha$，则 `0`+$S$ 编码 $\alpha+1$
3. 若 $S_0, S_1, S_2,\ldots$ 编码 $\alpha_0,\alpha_1,\ldots$，则按"每隔一位嵌入"的方式交织成 $T$（首位置 1），$T$ 编码 $\sup\{\alpha_i\}$

例：
- `1000000...` $\sim 0$
- `0100000...` $\sim 1$
- `0010000...` $\sim 2$
- `100100000010000...` $\sim \omega$

## $\Sigma_\infty(n)$：ITTM 的 BB 函数

定义为 $n$ 状态 ITTM（空白输入）所能输出的最大有限自然数 $k$（输出纸带为 $1^k 0^\infty$）。

不可计算函数，对角化所有 ITTM 可计算函数。

## $\mathcal{O}^+$ 和 $\mathcal{O}^{++}$ 序数记号

将 Kleene's $\mathcal{O}$ 推广到 ITTM：

**$\mathcal{O}^+$**：用 ITTM 可计算偏函数枚举 $f_0,f_1,\ldots$ 替换原 $\mathcal{O}$ 中的部分递归函数族。
- 1. $0\in K$, $\mathcal{O}^+(0)=0$
- 2. $n\in K$, $\mathcal{O}^+(n)=\alpha \Rightarrow 2^n\in K$, $\mathcal{O}^+(2^n)=\alpha+1$
- 3. $\forall n: f_i(n)\in K, f_i(n)<_{\mathcal{O}^+}f_i(n+1) \Rightarrow 3\cdot 5^i\in K$, $\mathcal{O}^+(3\cdot 5^i)=\sup_k\mathcal{O}^+(f_i(k))$

可表达所有 $<\lambda$ 的序数。

**$\mathcal{O}^{++}$**：用 ITTM 最终可计算偏函数族；可表达所有 $<\zeta$ 的序数。

**注意**：无法将 $\mathcal{O}^+, \mathcal{O}^{++}$ 推至 $<\Sigma$，因为 ITTM 可意外输出多个序数（"通用 ITTM"可意外输出所有意外可写序数）。

## 与递归记号的对比

| 记号 | 增长率上限 |
|------|-----------|
| 标准 BB $\Sigma(n)$ | $\omega_1^{CK}$ |
| 2 阶 BB $\Sigma_2(n)$ | $\omega_2^{CK}$ |
| $m$ 阶 BB $\Sigma_m(n)$ | $\omega_m^{CK}$ |
| $\Xi(n)$ | $\varphi(1,0)^{CK}$ |
| ITTM $\Sigma_\infty(n)$ | $\sim \lambda$ 或 $\zeta$ 等级 |

ITTM 比任何有限阶神谕机都强：能在超限步内进行计算，可以处理 $\Pi^1_1$ 完全集等。

## 在超 Turing 机分类中的位置

- **$\Delta_2$**：$\omega$ 步 ITTM
- **$\Delta_{n+1}$**：$\omega\cdot n$ 步 ITTM
- **$\Delta_\omega$**：$<\omega^2$ 步 ITTM

## 物理可实现性

需要无限可分时间或无限快加速，在已知物理学中无支持。属于纯数学构造。
