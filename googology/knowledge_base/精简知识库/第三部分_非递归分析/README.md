# 第三部分 非递归分析（精简版）

本部分讨论 ZFC 集合论与一阶逻辑的形式化基础，并在此之上引入大数数学中用于刻画非递归（即无法以纯递归方式构造）序数的折叠记号体系。

## 章节

- [集合与序数](集合与序数.md)：ZFC 公理体系、基数、序数、超限归纳、可构造宇宙的预备。
- [形式逻辑](形式逻辑.md)：命题逻辑 L、一阶谓词逻辑 K、形式算术 PA、Gödel 不完备定理。
- [反射折叠记号](反射折叠记号.md)：$\Pi_n$ 反射序数、不动点 / 容许点 / Mahlo 点 / 不可转换点 / $\Pi_3 \cdots \Pi_\omega$ 反射，配套 OCN 折叠规律。
- [稳定折叠记号](稳定折叠记号.md)：$\Sigma_1$ 稳定 $\lambda\alpha.f(\alpha)$、单段 / 多段稳定链、非 Gandy 现象、方括号稳定。
- [投影折叠记号](投影折叠记号.md)：二阶 / 高阶投影序数 $\alpha,\beta,\dots$，向上投影 $S$。
- [强非递归序数](强非递归序数.md)：高阶反射 $\Pi^m_n$、高阶稳定（完全 $\Sigma_n$ 稳定）、高阶容许、间隙序数、公理体系模型（$L_\alpha\models KP\cdots/ZFC$）、$\omega_1^L$、最大可数集 $C_n$。

## 强度对应链条（自下而上）

$$
\text{容许 }\Omega \;<\; \text{递归不可达 }I \;<\; \text{递归 Mahlo }M \;<\; \text{不可转换 }N \;<\; \text{递归弱紧致 }K=\Pi_3 \;<\; \Pi_\omega \;<\; \lambda\alpha.(\alpha+1)\;<\; \lambda\alpha.\Omega_{\alpha+1} \;<\; \omega\text{-段稳定链} \;<\; \text{二阶投影 }\alpha \;<\; \text{三阶投影 }\beta \;<\; \text{向上投影 }S \;<\; \text{完全 }\Sigma_1\text{ 稳定} \;<\; \omega_1^L
$$
