# DaVinci 数 例子

## 提出者

DaVinci103 于 2024 年提出。理想强度远超 Rayo 数与大数花园数 (LNG)。良定性尚不清楚。

## 核心思想

Rayo 数与 LNG 都在**递归理论**中定义。DaVinci 数试图：
- 使用元理论创建比任何递归理论都更具表现力的**非递归理论** $\mathbf{T}$
- 在 $\mathbf{T}$ 中定义可对角化所有递归理论的大数

故 DaVinci 数应远超 Rayo 数与 LNG。

## 形式构造

工作环境：在 $\mathrm{ZFC}$ 中讨论。

### 步骤 1：基础语言 $L$

集合论语言 $L$：变量项 $x_n$（$n\in\mathbb{N}$）。

字符串是 $L$ 中的**项**当且仅当它是变量项、常数项或函数应用项 $b(a_1,\ldots,a_n)$。

字符串是 $L$ 中的**合法公式**当且仅当形如以下之一：
- $a\in b$
- $b(a_1,\ldots,a_n)$（$b$ 为 $n$ 元谓词项）
- $\neg(\varphi)$
- $(\varphi)\to(\psi)$
- $\forall a[\varphi]$（$a$ 为变量项，$\varphi$ 中无 $\forall a$）

### 步骤 2：扩展语言族 $\mathcal{L}$

$\mathcal{L}$ = 所有通过下列方式扩展 $L$ 的语言之集：
1. 有限多个常数项 $c_n$
2. 有限多个 $m$ 元函数项 $f_n^m$
3. 有限多个 $m$ 元谓词项 $P_n^m$

### 步骤 3：扩展语言 $\mathbf{L}$

$\mathbf{L}$ = $L$ 加一元函数项 $M$。

### 步骤 4：递归理论族 $\mathcal{T}$

$\mathcal{T}$ = 所有使用某语言 $l\in\mathcal{L}$ 的递归理论之集，以肯定前件为推理规则，至少满足七条命题/谓词逻辑公理（$P\to P$；$P\to(Q\to P)$；分配律；逆否律；全称示例；全称分配；空量化等）。

故 $t\in\mathcal{T}$ 必有标准 $\mathbb{N}$-模型。

### 步骤 5：非递归理论 $\mathbf{T}$

$\mathbf{T}$ 使用语言 $\mathbf{L}$，含：
1. ZFC 公理（替换/限制模式覆盖所有 $\mathbf{L}$ 合法公式）
2. 对每 $t\in\mathcal{T}$，公理 $M(t)\models t$
3. 对每 $t\in\mathcal{T}$，公理 $M(t)$ 用标准 $\mathbb{N}$

注意 $\mathcal{T}$ 是真类，故 $\mathbf{T}$ 是非递归理论。

### 步骤 6：在 $\mathrm{ZFC}+\mathrm{Con}(\mathbf{T})$ 中讨论

构造语言层次 $A_n$（$n\in\mathbb{N}$）：
- 项：$x_i$（$i\le n$）；或 $M(x)$（$x$ 是 $A_m$ 项，$m<n$）
- 合法公式：$x\in y$（$x,y$ 是 $A_n$ 项）；$\neg(\varphi)$（$\varphi$ 是 $A_m$ 公式，$m<n$）；$(\varphi)\to(\psi)$

### 步骤 7：函数层次 $F_n$ 与关系层次 $R_n$

$F_n$ 是 $n+1$ 元函数（真类），第一参数是 $A_n$ 的项，其余是集合：
- 若 $a$ 是变量项 $x_i$，$F_n(a,x_0,\ldots,x_n)=x_i$
- 若 $a=M(b)$，$F_n(a,\ldots)=M(F_{n-1}(b,x_0,\ldots,x_{n-1}))$

$R_n$ 是 $n+1$ 元关系，第一参数是 $A_n$ 合法公式：
- $R_n(a\in b,\ldots)$ 当且仅当 $F_n(a,\ldots)\in F_n(b,\ldots)$
- $R_n(\neg\psi,\ldots)$ 当且仅当 $\neg R_{n-1}(\psi,\ldots)$
- $R_n(\psi\to\xi,\ldots)$ 类似

### 步骤 8：DaVinci 数定义

DaVinci 数 $N$ 是大于任意 $k$ 的最小数，使得存在语言 $A_{10^{100}}$ 的合法公式 $\varphi$ 满足：
$$\forall x_0\bigl[x_0=k \Leftrightarrow \forall x_1\exists x_2\cdots\forall x_{10^{100}-1}\exists x_{10^{100}}\bigl[R_n(\varphi, x_0, x_1, \ldots, x_{10^{100}})\bigr]\bigr].$$

即用 $10^{100}$ 个交替量词嵌套出"$x_0=k$ 当且仅当某关系 $R_n$ 成立"，而 DaVinci 数是无法被这样的公式刻画的最小数。

## 强度估计

预期 $N \gg \mathrm{LNG}$。

**理由**：
- LNG 在递归理论中定义（属于 $\mathcal{T}$）
- 故定义 LNG 的理论可用 $\mathbf{L}$ 表示，并在 $\mathbf{T}$ 中对角化
- 因此 $\mathbf{T}$ 中的 DaVinci 函数能"看到"并超越 LNG 的构造

## 良定性问题

未知。困难点：
- 引用了元理论 $\mathrm{ZFC}+\mathrm{Con}(\mathbf{T})$，需保证 $\mathbf{T}$ 的一致性
- $F_n, R_n$ 是真类，需保证在 $\mathbf{T}$ 中的形式化无矛盾
- $\mathcal{T}$ 是所有递归理论的真类，自指潜在风险

DaVinci103 与 P 進大好きbot 等社区研究者尚在审视。

## 与 Rayo / LNG 的层次

| 层次 | 函数 | 工作语言 | 工作理论 |
|------|------|---------|---------|
| 一阶可定义 | Rayo | FOST | (隐式 ZFC) |
| 加 $U$ 函数符 | LNG | FOST + $U$ | ZFL + $U_1, U_2, U_3$ |
| 加 $M$ 函数符的非递归理论 | DaVinci | $\mathbf{L} = L + M$ | $\mathbf{T}$（非递归，含 $\forall t\in\mathcal{T}: M(t)\models t$）|

每层"语义对角化"前一层。

## 与"被否定的尝试"的对比

Little Bigeddon、BIG FOOT、Sasquatch 等都试图通过更高阶的逻辑或模型论构造，但因循环引用、模型未明等失败。DaVinci 数的精确度更高，但仍待严格验证。
