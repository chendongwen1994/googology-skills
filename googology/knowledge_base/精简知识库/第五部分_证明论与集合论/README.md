# 第五部分 *证明论与集合论（精简版）

本部分给出证明论与集合论中关于"大数"的核心骨架：以**证明论序数 (PTO)** 为尺度，将各阶算术与集合论体系按其一致性强度排成层级；以**序数折叠函数 (OCF)** 为工具，把不可数（甚至大基数）的递归类比折叠为可计算的递归记号；并以**大基数公理**作为更强的一致性强度上界。

## 子目录

- [证明论序数](证明论序数.md)
  - 证明论序数的定义与切割消除
  - 一阶算术体系：PA / IΣn / Q / R 的 PTO
  - 二阶算术体系：RCA0 / WKL0 / ACA0 / ATR0 / Π11-CA0 / Z2
  - KP 集合论族：KP / KPi / KPM / KPM+
  - ZFC / ZF / Z / NBG 与大基数扩张
  - PTO 与大数函数（Hardy 函数 / Kruskal / tree(n)）

- [证明论记号](证明论记号.md)
  - 四种 OCF 范式（ψ / θ / C / ϑ）
  - 经典 OCF：Bachmann ψ、Feferman θ、Buchholz ψ、Wilken θ、Wilken-Weiermann θ、Weiermann θ
  - 二阶强化：Towsner Π11-CA0 / Π12-CA0 OCF
  - 不可达层：Jäger / Jäger-Buchholz / Setzer 不可达 OCF
  - Mahlo 层：Buchholz / Setzer / Rathjen Mahlo OCF
  - 反射层：Rathjen 弱紧致 OCF、Duchhardt Π4 OCF、Stegert 反射 OCF
  - Arai 系列：简化版反射、Π11 反射、Π1-收集、Z2 OCF
  - 序数图：Takeuti / Arai Mahlo / Π3 / Πω 反射
  - 稳定与概括：Rathjen 稳定 OCF、Rathjen pfec Π12-概括 OCF

- [大基数](大基数.md)
  - 大基数公理与一致性强度
  - 超限基数 ℵα、不可达、Mahlo
  - 弱紧致、不可描述、Erdős/Ramsey/Rowbottom/Jónsson
  - 可测基数及其度量
  - 强、Woodin、超强、强紧致、超紧致、可扩展、Vopěnka、巨大
  - Rank-to-Rank（I0–I3）、Reinhardt、Berkeley
  - 初等嵌入 j: V→M 与 crit(j)

## 阅读顺序建议

1. 先看 PTO 概念与 PA→ε0 的范式；
2. 学习 Bachmann ψ / Buchholz ψ，掌握 OCF 的"折叠—收集"范式；
3. 沿 Mahlo→弱紧致→Π_n 反射→稳定→Π12 概括的层级线，理解大基数与 OCF 的对偶；
4. 在每一层对照大基数定义，体会"嵌入临界点 = OCF 主参数"的对应。
