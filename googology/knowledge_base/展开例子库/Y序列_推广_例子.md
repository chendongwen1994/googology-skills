# Y 序列推广 — ω-Y / 理想 ω-Y / n-Y / Magma / 山脉记号 例子

## 1. ω-Y 序列

ω-Y 将山脉图扩展到 $\omega^\omega$ 行，引入"$n$ 阶分隔线"：跨过 $n$ 阶分隔线复制时，左/右腿行差需为 $\omega^{n-1}$。

### 极限
$$\omega\text{-}Y(1,\omega)$$ 

### 展开规则要点
1. 找根列与作用区。
2. 对填充边复制以填补轮廓边提升的缝隙。
3. 非轮廓边右腿向右平移，平移列数 = 末列位置 − 根列位置；若该腿端不被作用区轮廓边指到，无需上移；否则上移到行差 = $\delta_0$。
4. 自上而下递归处理各根列元素。

## 2. 理想 ω-Y（无提升对照）

记号约定：理想提升 Y、ω-Y、ω-Y(无 1,3,4,3 提升)、ω-Y(无 1,3,4,2,5,7,5 提升)、III ω-Y。

### 关键追平表

$$\begin{aligned}
\text{理想提升}Y(1,3,4) &=\omega\text{-}Y(1,3,4)=\omega\text{-}Y(1,3,5)(\text{无}1,3,4,3\text{提升})\\
&=\omega\text{-}Y(1,3,7)(\text{无}1,3,4,2,5,7,5)=III\,\omega\text{-}Y(1,3,4)\\[4pt]
\text{理想}Y(1,3,4,2,5,6,5) &=\omega\text{-}Y(1,3,4,3)(\text{无}1,3,4,3\text{提升})=III\,\omega\text{-}Y(1,3,4,3)\\[4pt]
\text{理想}Y(1,3,4,2,5,7) &=\omega\text{-}Y(1,3,4,7,9)(\text{无}1,3,4,3)=III\,\omega\text{-}Y(1,3,4,7,9)\\[4pt]
\text{理想}Y(1,3,4,3) &=\omega\text{-}Y(1,3,4,3)=III\,\omega\text{-}Y(1,3,8)\\[4pt]
\text{理想}Y(1,3,5) &=\omega\text{-}Y(1,3,7)=\omega\text{-}Y(1,3,7,15)(\text{无}1,3,4,3)\\[4pt]
\text{理想}Y(1,3,7) &=\omega\text{-}Y(1,3,7,7)=\omega\text{-}Y(1,3,7,15,13,23)(\text{无}1,3,4,3)\\[4pt]
\text{理想}Y(1,3,8) &=\omega\text{-}Y(1,3,8)
\end{aligned}$$

至 $(1,3,8)$ 处几种序列发生追平。

## 3. n-Y 序列

绘制 ω-Y 山脉图至 $\omega^{1+n}$ 行截止。两版本：C n-Y（绘图过程进行提取）/ D n-Y（绘图过程不提取）。

### C n-Y 关系
$$C\,n\text{-}Y(1,\omega)=C(n+1)\text{-}Y(1,3)$$

### D n-Y 关系
$$D\,n\text{-}Y(1,\omega)=D(n+1)\text{-}Y(1,n+3)$$

### D 2-Y 与 C 2-Y 对照（节选）

$$\begin{aligned}
D\,2\text{-}Y(1,3) &= C\,2\text{-}Y(1,2,5)\\
D\,2\text{-}Y(1,3,4,3) &= C\,2\text{-}Y(1,2,5,9,5)\\
D\,2\text{-}Y(1,3,7) &= C\,2\text{-}Y(1,2,5,12)\\
D\,2\text{-}Y(1,3,8) &= C\,2\text{-}Y(1,2,5,13)\\
D\,2\text{-}Y(1,4) &= C\,2\text{-}Y(1,3)\\
D\,2\text{-}Y(1,4,5,3) &= C\,2\text{-}Y(1,3,4,2,6,11,5)\\
D\,2\text{-}Y(1,4,5,4) &= C\,2\text{-}Y(1,3,4,2,6,11,6)\\
D\,2\text{-}Y(1,4,11,4) &= C\,2\text{-}Y(1,3,4,3)\\
D\,2\text{-}Y(1,4,12) &= C\,2\text{-}Y(1,3,5)\\
D\,2\text{-}Y(1,4,15) &= C\,2\text{-}Y(1,3,8)\\
D\,2\text{-}Y(1,5) &= C\,2\text{-}Y(1,3,12)\\
D\,2\text{-}Y(1,5,11) &= C\,2\text{-}Y(1,3,12,42)\\
D\,2\text{-}Y(1,6) &= C\,2\text{-}Y(1,4)
\end{aligned}$$

## 4. Magma 四种规则对照

### 第一个分歧点（Weak vs Medium/Strong）
$$\begin{aligned}
\text{Weak}: Y(1,3,3) &= \text{Medium}: Y(1,3,2,5,5) = \text{Strong}: Y(1,3,2,5,5)
\end{aligned}$$

### Medium 与 Strong 第一个分歧
$$\begin{aligned}
\text{Weak}: Y(1,3,4,2,5,6,5) &= \text{Medium}: Y(1,3,2,5,6,5)\\
&= \text{Strong}: Y(1,3,2,5,6,4,9,10,9)
\end{aligned}$$

### 主要节点对照
$$\begin{aligned}
\text{Weak}: Y(1,3,4,3) &= \text{Medium}: Y(1,3,2,5,7,5)\\
&= \text{Strong}: Y(1,3,2,5,6,4,9,13,18,13)\\[4pt]
\text{Weak}: Y(1,3,5) &= \text{Medium}: Y(1,3,3) = \text{Strong}: Y(1,3,2,5,6,4,9,13,19)\\
\text{Weak}: Y(1,3,6) &= \text{Medium}: Y(1,3,4) = \text{Strong}: Y(1,3,2,5,6,4,9,13,20)\\
\text{Weak}: Y(1,3,7) &= \text{Medium}: Y(1,3,5) = \text{Strong}: Y(1,3,2,5,6,4,9,14)\\
\text{Weak}: Y(1,3,7,8) &= \text{Medium}: Y(1,3,5,2,5,10,11)\\
&= \text{Strong}: Y(1,3,5,2,5,10,11)\quad(\text{第一个非平凡追平})
\end{aligned}$$

### 三种 magma 在 $(1,3,8)$ 处全部追平
$$\text{Weak}=\text{Medium}=\text{Strong}: Y(1,3,8)$$

## 5. 弱化序列 −2-Y / −3-Y 对照（传递丢失示例）

$-2$-Y 规则：$-2\text{-}Y(1,2,2)=(1,2,1,1,1,1,\dots)$（传递丢失）。

$$\begin{aligned}
-2\text{-}Y(1) &= 1, & -2\text{-}Y(1,2) &= \omega\\
-2\text{-}Y(1,2,2) &= \omega\cdot 2, & -2\text{-}Y(1,3) &= \omega^2\\
-2\text{-}Y(1,4) &= \omega^3, & -2\text{-}Y(1,\omega) &= \omega^\omega
\end{aligned}$$

$-3$-Y（更弱）：
$$\begin{aligned}
-3\text{-}Y(1,2) &= \omega, & -3\text{-}Y(1,3) &= \omega\cdot 2\\
-3\text{-}Y(1,4) &= \omega\cdot 3, & -3\text{-}Y(1,\omega) &= \omega^2
\end{aligned}$$

## 6. 山脉记号（HypCos）展开例

### ωMN 主流表达式
$$f(n)=()\underbrace{(,,\cdots,,1)}_{n\text{ 个逗号}}[n]$$

### 简单规则
- 零规则：$[n]=n$。
- 后继规则：$A_1A_2\cdots A_X()[n]=A_1A_2\cdots A_X^{n^2}$。

### 减一操作（要点）
设右上角分隔符为 $k$ 重逗号；右上角沿左腿向左下到行标 $A$，沿右腿向下到行标 $B$：
- $k=1$：删右上角；
- $k>1$：若 $A+(k-1\text{重逗号})\le B$ 则删右上角，否则把 $k$ 改为 $k-1$；
- 把根元素上方元素复制到最右列上方。

### 行标加运算
$$[A_1\oplus A_2\oplus\cdots\oplus A_n]+B=[A_1\oplus\cdots\oplus A_j\oplus B],\qquad j=\max\{i\le n\mid A_i\ge B\}\cup\{0\}$$

### 推广
ωMN $\to$ $\omega^2$MN $\to$ $\omega^\omega$MN，可视为 Y 系列记号的进一步推广，目前仍是序数记号研究的活跃前沿。
