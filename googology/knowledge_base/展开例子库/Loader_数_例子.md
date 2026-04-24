# Loader 数 例子

## 程序

David Loader 在 2001 年 Bignum Bakeoff 提交的 loader.c（512 字符 C 程序）实现 Huet-Coquand 构造演算 λPω 的解析+类型检查+证明搜索。

## 关键函数

- `Pair(yy, xx) = 2^xx · (2yy+1)`（双射对编码）
- `Subst, Apply`：β 约化
- `Derive(xx)`：把 xx 解析为构造演算证明，返回所证定理的编码

## 主程序

`main = Derive(Derive(Derive(Derive(Derive(99)))))`，输出即 Loader 数 = D⁵(99)。

## 直观

D(n) ≈ "构造演算中可在 < log₂(n) 步内证明存在的最大数"。Church 编码自然数 N 对应值 ≈ 2 ↑↑ (9 + 2N)。

## 强度

- D(D(xx)) 可证 > 10^{10^{10^{100}}} 步骤的定理。
- D(n) 增长率 ~ PTO(λPω) = PTO(CoC)（构造演算证明论序数）。

## 简单证明示例

证明 ⊢ ∗ : □ 对应空 bit 流（Derive(0)）。
217 = 11011001₂ 编码证明 ⊢ (λx:∗.x) : (Πy:∗, ∗)。

注：本说明仅引用与解释 loader.c 程序，不对其作改进或增强。
