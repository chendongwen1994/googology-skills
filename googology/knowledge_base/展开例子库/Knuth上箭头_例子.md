# Knuth 上箭头 例子

> 出自 **第一部分 大数入门 / 初等递归记号**。具体展开 $a\uparrow^c b$ 的几个标准例子。

## 单箭头 $a\uparrow b=a^b$

$3\uparrow 3=27$，$3\uparrow 4=81$。

## 双箭头 $a\uparrow\uparrow b$（指数塔，高 $b$）

- $3\uparrow\uparrow 2=3^3=27$
- $3\uparrow\uparrow 3=3^{3^3}=3^{27}=7\,625\,597\,484\,987\approx 7.6\times 10^{12}$
- $3\uparrow\uparrow 4=3^{3^{3^3}}=3^{7.6\times 10^{12}}\approx 10^{3.6\times 10^{12}}$
- $3\uparrow\uparrow 5\approx 10^{10^{3.6\times 10^{12}}}$，4 层指数塔。

## 三箭头 $a\uparrow^3 b$

- $3\uparrow^3 2=3\uparrow\uparrow 3=7.6\times 10^{12}$
- $3\uparrow^3 3 = 3\uparrow\uparrow(3\uparrow\uparrow 3) = 3\uparrow\uparrow 7\,625\,597\,484\,987$
  - 即一座高约 $7.6\times 10^{12}$ 的 $3$ 指数塔；常被称为 **tritri**。

## 四箭头 $3\uparrow^4 3 = G(1)$

- $3\uparrow^4 3 = 3\uparrow^3(3\uparrow^3 3) = 3\uparrow^3 \mathrm{tritri}$
- 即把"高 tritri 的三箭头"再嵌套一次。
- $G(1)$ 是 Graham 数定义的起点（详见 `Graham数_例子.md`）。

## 右结合 vs 左结合

- 右结合：$3\uparrow 3\uparrow 3 = 3\uparrow(3\uparrow 3)=3^{27}=7.6\times 10^{12}$
- 左结合：$(3\uparrow 3)\uparrow 3=27^3=19\,683$
- 差距：右结合产出比左结合大约高 9 个数量级。多箭头时差距以指数塔放大。

## 与 FGH 对应

- $a\uparrow^m b\sim f_m(b)$ 量级；
- 故 $3\uparrow^n 3\sim f_n(3)$，$f_\omega(n)\approx n\uparrow^n n$。
