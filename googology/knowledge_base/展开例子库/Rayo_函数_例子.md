# Rayo 函数与 Rayo 数 例子

## 起源故事

2007 年，Adam Elga 与 Agustín Rayo 在 MIT 进行"大数比赛"，规则：
1. 不能使用原始语义词汇（如"比迄今为止人类命名的任何数字都大的最小数"）
2. 后一个数不能简单由前一个 +1 等容易抵达
3. 可使用任何形式化数学语言

Rayo 取胜，提出的就是 **Rayo 数**。

## 通俗定义

$\mathrm{Rayo}(n)$ = 不能用 $\le n$ 个一阶集合论字符的公式所定义的最小自然数。

$$\mathrm{Rayo} = \mathrm{Rayo}(10^{100}).$$

## 形式定义

**Tarski 真定义** $\mathrm{Sat}([\varphi], s)$（$s$ 是赋值）：满足
$$\forall R\bigl\{\,\forall[\psi], t: R([\psi],t)\Leftrightarrow$$
- $([\psi]=$"$x_i\in x_j$"$\wedge t(x_i)\in t(x_j))$
- $\vee([\psi]=$"$x_i=x_j$"$\wedge t(x_i)=t(x_j))$
- $\vee([\psi]=$"$(\neg\theta)$"$\wedge \neg R([\theta],t))$
- $\vee([\psi]=$"$(\theta\wedge \xi)$"$\wedge R([\theta],t)\wedge R([\xi],t))$
- $\vee([\psi]=$"$\exists x_i(\theta)$"$\wedge \exists t': R([\theta],t')$，$t'$ 是 $t$ 改 $x_i$ 后的副本$)$

$\Rightarrow R([\varphi],s)\bigr\}$.

**$n$-Rayo 可命名**：自然数 $m$ 是 $n$-Rayo 可命名的，若存在长度 $<n$、唯一自由变元 $x_1$ 的公式 $\varphi(x_1)$ 使：
1. 存在赋值 $s$ 满足 $s(x_1)=m, \mathrm{Sat}([\varphi],s)$
2. 任何赋值 $t$ 满足 $\mathrm{Sat}([\varphi],t)$ 必有 $t(x_1)=m$

$\mathrm{Rayo}(n)$ 是大于所有 $n$-Rayo 可命名数的最小数。

## 公式长度规则

$$L(x_i\in x_j)=L(x_i=x_j)=3,$$
$$L(\neg A)=L(A)+3,\quad L(A\wedge B)=L(A)+L(B)+3,\quad L(\exists x_i A)=L(A)+4.$$

## 精确低值与典型公式

### $\mathrm{Rayo}(0)=\cdots=\mathrm{Rayo}(9)=0$

长度 $\le 9$ 时穷举：长度 3 仅 $x_i\in x_j, x_i=x_j$ 等；长度 6 是其否定；长度 7 是 $\exists x_i(\cdots)$；长度 9 共 82 种，无一对应自然数。

### $\mathrm{Rayo}(10)=\cdots=\mathrm{Rayo}(19)=1$

定义 $0=\emptyset$ 用 10 字符：
$$0 = \emptyset = (\neg\exists b(b\in a)).$$

故 $\mathrm{Rayo}(10)=1$。穷举 10–19 长度无 2 的表达。

### $\mathrm{Rayo}(30)\ge 2$

定义 $1=\{\emptyset\}$ 用 30 字符：
$$1 = \{\emptyset\} = (\exists b(b\in a) \wedge (\neg\exists b((b\in a \wedge \exists c(c\in b))))).$$

### $\mathrm{Rayo}(56)\ge 3$，$\mathrm{Rayo}(88)\ge 4$

通项：自然数 $n$ 可用 $34+20n$ 字符定义，故
$$\mathrm{Rayo}(34+20n) > n.$$

## 强下界：$V_n$ 构造

定义 $\mathrm{Is}\,V_5(x_i)$ 用 340 字符识别 von Neumann 层次 $V_5$。$V_n$ 用 $260+20n$ 字符。从而
$$\mathrm{Rayo}(260+20n) > 2\uparrow\uparrow n.$$

代入：
- $\mathrm{Rayo}(320) > 16$
- $\mathrm{Rayo}(340) > 65\,536$
- $\mathrm{Rayo}(360) > 2^{65\,536}$
- $\mathrm{Rayo}(380) > 2^{2^{65\,536}}$

## 封装 Turing 机的 Shift 函数

通过定义有序对、自然数、加法、Turing 机配置、转换函数 IsTranFunc 等，最终用 7901 字符表达 $\mathrm{Shift}(2^{65536})=x_1$，得到
$$\mathrm{Rayo}(7901) > S(2^{65536}),$$
$$\mathrm{Rayo}(7339) > S(2^{65536}-1).$$

由此 Rayo 函数远超 BB 函数。

## ML 函数

$\mathrm{ML}(n)$ 是 Rayo 的弱化版本（解释为某特定集合中的真而非整体）：
$$\mathrm{Rayo}(11424+42n) > \mathrm{ML}(2\uparrow\uparrow n),$$
$$\mathrm{ML}(2n+13) \ge 2\uparrow\uparrow 2^n.$$

## 增长率

$$\mathrm{Rayo}(n) \sim \sigma$$
其中 $\sigma$ 应为某个非递归可数序数。具体值未知。

## 与 Berry 悖论的区别

"不能用 20 个字描述的最小数"本身少于 20 个字 → 矛盾（**Berry 悖论**），源于自然语言的模糊性。

Rayo 数采用形式化一阶集合论 (FOST)，规则明确，不直接产生悖论。但仍有争议：使用一阶逻辑公理时必须预先指定模型。根据某些分析，Rayo 数可能仍非完全良定义，强度未必如预期。

## 与计算机程序的区别

- 计算机程序总是递归的
- 一阶逻辑不是递归的，描述能力远超任何编程语言
- 故 Rayo 函数远超所有 BB 类函数（递归地或被神谕机加强）
