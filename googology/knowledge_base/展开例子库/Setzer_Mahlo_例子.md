# Setzer Mahlo OCF 例子

## 1. 框架

Setzer 在不可达类型论记号上叠加 Mahlo 反射：
- 引入 universe-of-Mahlo-universes；
- $\chi^S$ 函数实现为类型论中的"反射 universe 取最小值"。

## 2. 强度

PTO 达 KPM 范围，与 Rathjen Mahlo OCF 等价。

## 3. 应用

类型论实现允许在 Agda / Coq 中机械验证 KPM 的局部一致性陈述。

## 5. Setzer Mahlo OCF 的精细构造

§16.14 在 Mahlo 基数 $M$ 上叠加反射判定，对应类型论中 Mahlo universe 的 OCF 编码（Setzer-Palmgren 论文 §4）：

- **NF 范式**：定义 $\gamma=_{\mathrm{NF}}'\delta+\rho$、$\gamma=_{\mathrm{NF}}\phi\delta\rho$、$\gamma=_{\mathrm{NF}}\Omega_\delta$，并令
$$\gamma=_{\mathrm{NF}}\psi_\kappa\alpha\;:\Leftrightarrow\;\gamma=\psi_\kappa\alpha\land\kappa,\alpha\in C_\kappa(\alpha).$$
- **闭包递归**：
$$C_0(\alpha,\beta):=\beta\cup\{0,M\}$$
$$C_{n+1}(\alpha,\beta):=C_n(\alpha,\beta)\cup\{\gamma\mid\exists\delta,\rho\in C_n(\alpha,\beta).\,\gamma=_{\mathrm{NF}}'\delta+\rho\lor\gamma=_{\mathrm{NF}}\phi\delta\rho\lor\gamma=_{\mathrm{NF}}\Omega_\delta\lor\gamma=_{\mathrm{NF}}\psi_\delta\rho\}$$
- **反射尺度** $\mathrm{SC}_\kappa(\alpha)$、$G_\kappa(\alpha)$ 按 $\min\{n\mid\alpha\in C_n(\Lambda,0)\}$ 同时递归，关键分支：
$$\mathrm{SC}_\kappa(\alpha)=\begin{cases}\{\alpha\}&\alpha=\psi_\pi\gamma<\kappa\\mathrm{SC}_\kappa(\pi)\cup\mathrm{SC}_\kappa(\gamma)&\kappa\le\alpha=\psi_\pi\gamma,\,\gamma,\pi\in C_\pi(\gamma)\end{cases}$$
$$\mathrm{sc}_\kappa(\alpha):=\begin{cases}\mathrm{SC}_\kappa(\alpha)&\kappa=M\\emptyset&\text{否则}\end{cases}$$
（即 Mahlo 反射仅在 $\kappa=M$ 层激活，对应 universe-of-Mahlo-universes 的"反射全域"。）
- **项系统**：$T'$（项）、$\mathrm{Suc}'$（后继）、$P'$（加法主数）、$G'$（$\Gamma$ 数）、$R'$（正则基数）、$\mathrm{Fi}'$（$\Omega$ 不动点）、$I'$（不可达基数 = $\Omega$ 的正则不动点）、$\mathrm{Car}'$（基数）。归纳：$0_{OT}\in T'$；$\phi'_{ab}\in P'$；若 $b\in T',\pi\in R'$ 则 $\psi_\pi b\in G'$，且 $\pi=M\Rightarrow\psi_\pi b\in I'$，$\pi\in I'\Rightarrow\psi_\pi b\in\mathrm{Fi}'$；$\Omega'_a\in G'$，$a\in\mathrm{Suc}'\Rightarrow\Omega'_a\in R'$；$M\in I'$。包含链：$I'\subset R'\subset G'\subset P'\subset T'$，$I'\subset\mathrm{Fi}'\subset\mathrm{Car}'\subset G'$。
- **强度匹配**：MLM ≡ KPM，$\mathrm{PTO}=\psi_{\Omega_1}(\varepsilon_{M+1})$（与 Buchholz §16.13 一致）；详见 Setzer 1998《Extending Martin-Löf Type Theory by One Mahlo-Universe》§4。
