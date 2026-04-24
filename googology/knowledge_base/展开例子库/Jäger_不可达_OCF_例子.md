# Jäger 不可达 OCF 例子

## 1. 设置

设 $I$ = 第一个不可达基数项；$\pi$ 取遍 $I$ 之下的正则基数（包含 $\Omega$）。

## 2. 定义

集合 $C(\alpha, \beta)$ 闭于 $0, \Omega, I, +, \omega^\cdot, \psi_\pi$：

$$\psi_\pi(\alpha) := \min\{\beta < \pi : C(\alpha, \beta) \cap \pi \subseteq \beta, \alpha \in C(\alpha, \beta)\}$$

## 3. 关键值

- $\psi_\Omega(\alpha)$ 复刻 Bachmann ψ；
- $\psi_I(0) = $ 第一个 $\Omega$-不动点；
- $\psi_\Omega(\psi_I(0)) > \Gamma_0$；
- $\psi_\Omega(\varepsilon_{I+1}) = \mathrm{PTO}(\mathrm{KPi}) = \mathrm{PTO}(\Delta^1_2\text{-CA} + \mathrm{BI})$。

## 4. 直觉

- $I$ 模仿 KPi 中"存在不可达"的内层；
- $\psi_\pi$ 在每个正则 $\pi$ 上各自折叠；
- 通过 $I$ 引入的额外"层级", PTO 比 Bachmann-Howard 高一个台阶。

## 5. OT(Jäger) 项规范形式

**前置定义**：$M_0$ = 最小 Mahlo 基数。$P$ = 加法主数集；$S$ = 强临界序数集；$R$ = 不可数正则序数集；$L$ = 极限序数集。

**Veblen 与不可达枚举**：
$$\phi_\alpha = \mathrm{Enum}(\{\beta \in P \mid \forall \gamma < \alpha\,(\phi_\gamma(\beta)=\beta)\}),$$
$$I_\alpha = \mathrm{Enum}(\mathrm{cl}(\{\beta \in R \mid \forall \gamma < \alpha\,(I_\gamma(\beta)=\beta)\})),$$
其中 $\mathrm{cl}(X) = X \cup \{\alpha \mid 0 \ne \alpha = \sup(X \cap \alpha)\}$。

**γ⁻ 函数**：对 $\gamma \in R$，若 $\gamma =_{NF} I_\alpha(0)$ 则 $\gamma^- = 0$；若 $\gamma =_{NF} I_\alpha(\beta+1)$ 则 $\gamma^- = I_\alpha(\beta)$。

**定义 16.18（Jäger ψ）**：
$$
\begin{aligned}
&\kappa^- \cup \{\kappa^-\} \subseteq C^n_\kappa(\alpha),\\
&S(\gamma) \subseteq C^n_\kappa(\alpha) \Rightarrow \gamma \in C^{n+1}_\kappa(\alpha),\\
&\beta,\gamma \in C^n_\kappa(\alpha) \Rightarrow I_\beta(\gamma) \in C^{n+1}_\kappa(\alpha),\\
&\gamma < \pi < \kappa \land \pi \in C^n_\kappa(\alpha) \Rightarrow \gamma \in C^{n+1}_\kappa(\alpha),\\
&\gamma < \alpha \land \gamma,\pi \in C^n_\kappa(\alpha) \land \gamma \in C_\pi(\gamma) \Rightarrow \psi_\pi(\gamma) \in C^{n+1}_\kappa(\alpha),\\
&C_\kappa(\alpha) = \bigcup\{C^n_\kappa(\alpha) \mid n < \omega\},\\
&\psi_\kappa(\alpha) = \min\{\xi \mid \xi \notin C_\kappa(\alpha)\}.
\end{aligned}
$$

**正规形式**：$\alpha =_{NF} \psi_\kappa(\beta) \iff \alpha = \psi_\kappa(\beta) \land \beta \in C_\kappa(\beta)$。

**OT(Jäger) 项构造**：递归定义 $T$：
1. $0 \in T$。
2. $\alpha =_{NF} \alpha_1 + \cdots + \alpha_n \land \alpha_1,\dots,\alpha_n \in T \Rightarrow \alpha \in T$。
3. $\alpha =_{NF} \phi_\beta(\gamma) \land \beta,\gamma \in T \Rightarrow \alpha \in T$。
4. $\alpha =_{NF} I_\beta(\gamma) \land \beta,\gamma \in T \Rightarrow \alpha \in T$。
5. $\alpha =_{NF} \psi_\kappa(\beta) \land \kappa,\beta \in T \Rightarrow \alpha \in T$。

**自然数编码**：用原始递归编码 $\langle \cdots \rangle$，引入：
$$a_1 \tilde{+} \cdots \tilde{+} a_n := \langle 2,a_1,\dots,a_n\rangle,\ \tilde{\phi}_a(b) := \langle 3,a,b\rangle,\ \tilde{I}_a(b) := \langle 4,a,b\rangle,\ \tilde{\psi}_a(b) := \langle 5,a,b\rangle.$$

**T,L,P,S,R 的递归**：$R \subset S \subset P \subset L \subset T$，
- $0 \in T$；
- $a_1,\dots,a_n \in H \land n>1 \land a_n \trianglelefteq \cdots \trianglelefteq a_1 \land a_n \ne 1 \Rightarrow a_1 \tilde{+}\cdots\tilde{+}a_n \in L$；
- 类似条件 $a_n = 1$ 时入 $T$；
- $a,b \in T \land e(b) \trianglelefteq a \land (a \notin S \lor b \ne 0) \Rightarrow \tilde{\phi}_a(b) \in H$；
- $a,b \in T \land f(b) \trianglelefteq a \land b \notin L \Rightarrow \tilde{I}_a(b) \in R$；
- $a,b \in T \land f(b) \trianglelefteq a \land b \in L \Rightarrow \tilde{I}_a(b) \in S$；
- $a \in R \land b \in T \land H_a(b) \triangleleft b \Rightarrow \tilde{\psi}_a(b) \in S$。

**辅助函数 e,f**：$e(\tilde{\phi}_a(b)) = a$；$f(\tilde{I}_a(b)) = a$；$f(\tilde{\psi}_a(b)) = f(a)$；其余为 0 或 a 自身（按上述递归）。

**u⁻ 与 H_u(a)**：见公式 (16.153)–(16.158)，对各项递归累积关键参数。

**强度**：$\psi(I_{1,0}) = \mathrm{PTO}(\mathrm{KPi})$，对应 $\Delta^1_2$-CA + BI。

Jäger 不可达 OCF 的项语言 OT 规范形式：
- **常项**：$0$、$\Omega_i$（$i<\omega$，第 $i$ 个不可达）、$I$（极限不可达上确界）；
- **二元运算**：$+$（自然和）、$\varphi$（二元 Veblen）、$\psi_\pi$（坍缩）；
- **范式条件**：$\psi_\pi(\alpha)$ 良形式当且仅当 $\alpha$ 已是 OT 项、$\pi\in\{\Omega_i,I\}$、且 $\alpha<\varepsilon_{\pi+1}$；
- **比较**：词典序 + 子项递归，按"先比较 $\pi$、再比较 $\alpha$"；
- **唯一性**：每个 $\alpha<\psi_\Omega(\varepsilon_{I+1})$ 有唯一 OT 范式表示；
- **强度**：$\mathrm{KPi}\equiv\Delta^1_2\text{-CA}+\mathrm{BI}$，PTO $=\psi_\Omega(\varepsilon_{I+1})$。
