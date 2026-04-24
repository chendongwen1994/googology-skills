# 第二部分 经典序数记号（精简版）

本部分介绍由"序数不动点"思想驱动而构造出的递归序数记号体系，以及它们在描述大数函数增长率中的核心作用。

## 章节

- [Veblen函数](Veblen函数.md)
  - 序数不动点 / Cantor 序数 ε, ζ, η
  - 二元 / 多元 / 序元 / 扩展序元 / 弱 Veblen 函数
- [序数折叠函数](序数折叠函数.md)
  - 非递归序数 Ω, Ω_n, Ω_α
  - Madore OCF (MOCF)：含递归序数 / 含 Ω / 含自然数下标 / 含序数下标
  - Buchholz OCF (BOCF)
  - BOCF 与 MOCF 的追平
  - FGH 与 SGH 的追平
- [PSS Hydra](PSS_Hydra.md)
  - PSS Hydra 与 ψ_n^H
  - 双行 BMS（Bashicu Matrix System）

## 关键里程碑序数

| 名称 | 缩写 | 表达 |
| --- | --- | --- |
| Cantor 序数 | SCO | $\varepsilon_0 = \varphi(1,0)$ |
| 第一临界序数 | CO | $\zeta_0 = \varphi(2,0)$ |
| 第二临界序数 | LCO | $\eta_0 = \varphi(3,0)$ |
| Feferman-Schütte | FSO | $\Gamma_0 = \varphi(1,0,0)$ |
| Ackermann 序数 | AO | $\varphi(1,0,0,0)$ |
| 大可数序数 | HCO | $\varphi(\omega,0)$ |
| Small Veblen | SVO | $\varphi(1@\omega)$ |
| Large Veblen | LVO | $\varphi(1@(1,0))$ |
| Bachmann-Howard | BHO | $\psi(\varepsilon_{\Omega+1})$ |
| Buchholz 序数 | BO | $\psi(\Omega_\omega)$ |
| 可数 takeuti-feferman-buchholz | TFBO | $\psi(\psi_\omega(0))$ |
| Bachmann-Isles | BIO | $\psi(\Omega_\Omega)$ |
| 扩展 Buchholz 序数 | EBO | $\psi(\Omega_{\Omega_{\dots}})$ |

## 与相邻部分的关系

- 上承"第一部分 大数入门"中的 FGH/SGH/HH 增长层次：序数即增长率指数。
- 下接"第三部分 非递归分析"：BHO 之上需引入更强的非递归序数（弱不可达 I，Mahlo 等）。
