# Beklemishev's Worm 例子

## 规则

Worm 是有限非负整数序列 (a_0, a_1, ..., a_k)。第 n 步：
1. 若末项 a_k = 0：删除之。
2. 否则 a_k → a_k − 1，并将 (a_0,…,a_{k-1}, a_k−1) 之后追加 n 个其副本（具体规则见原文）。

## 已知值

- Worm(1) = 3
- Worm(2) = 51
- Worm(n) 增长率为 ε0，等价 PA 一致性。

## Worm(1) 推演（草稿）

(1) → ... → 0，共 3 步。

## 独立性

Worm 终结独立于 PA，与 Goodstein/Hydra 同为 ε0 级证据。
