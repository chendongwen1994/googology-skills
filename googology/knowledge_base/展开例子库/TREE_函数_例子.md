# tree(n) 与 TREE(n) 函数 例子

## tree(n)：Friedman 弱 Kruskal

tree(n) 为 n 标号有限树最长序列 T_1, T_2, ..., 满足：|T_i| ≤ i + n，且 T_i 不同胚嵌入入任何后续 T_j。

### 小输入
- tree(0) = 1
- tree(1) = 2
- tree(2) = 5
- tree(3) ≥ 844424930131960
- tree(4), tree(5) 下界继续爆炸。

### 增长率

tree(n) ~ ϕ(1@ω) = SVO（Small Veblen Ordinal）。

## TREE(n)：Kruskal 标记+间隙

TREE(n) 为 n 个标号、间隙嵌入下不可两两嵌入的有限标号树最长序列长度。

### 小输入
- TREE(1) = 1
- TREE(2) = 3
- TREE(3) 远大于 Graham 数；TREE(3) > tree^{tree^{tree...(3)}}(3)（迭代 tree 多次）。

### 增长率

TREE(n) ~ ϕ(ω@ω)；独立于 ACA0 + Π¹₂-BI。
