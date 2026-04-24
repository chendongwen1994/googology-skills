# Bachmann ψ 例子

## 1. 定义回顾

设 $\Omega = \aleph_1$（或最小不可数基数项）。归纳定义集合 $C(\alpha)$：

- $0, \Omega \in C(\alpha)$；
- 若 $\beta, \gamma \in C(\alpha)$，则 $\beta + \gamma, \omega^\beta \in C(\alpha)$；
- 若 $\beta < \alpha$ 且 $\beta \in C(\alpha)$，则 $\psi(\beta) \in C(\alpha)$。

$$\psi(\alpha) := \min\{\beta < \Omega : C(\alpha) \cap \Omega \subseteq \beta\}$$

直觉："$\psi(\alpha)$ 是所有用 $0, \Omega, +, \omega^{\cdot}, \psi$ 在 $\alpha$ 步内可达的可数序数的下确界之外。"

## 2. 小例子

- $\psi(0) = \varepsilon_0$。理由：$C(0) = \{0, \Omega\}$ 闭于 $+,\omega^{\cdot}$ 即得 $\varepsilon_0$ 之下所有 Cantor 范式序数；$\varepsilon_0$ 自身 $\notin C(0)$。
- $\psi(1) = \varepsilon_1$。
- $\psi(\alpha) = \varepsilon_\alpha$（对 $\alpha < \zeta_0$）。
- $\psi(\Omega) = \zeta_0 = \varphi_2(0)$，第一个 $\varphi$-不动点。
- $\psi(\Omega^2) = \Gamma_0$，Feferman-Schütte 序数。
- $\psi(\Omega^\Omega) = \mathrm{LVO}$（大 Veblen 序数）。
- $\psi(\Omega^{\Omega^\Omega}) = \mathrm{SVO}$（小 Veblen 序数 — 注意命名习惯有反复）。
- $\psi(\varepsilon_{\Omega+1}) = $ Bachmann-Howard 序数 = PTO(KPω) = PTO(ID1)。

## 3. Bachmann-Howard 序数

$\psi(\varepsilon_{\Omega+1})$ 是 Bachmann ψ 的极限。它精确刻画：
- $\mathrm{KP}\omega$ 的 PTO；
- $\mathrm{ID}_1$（一个单调归纳定义）的 PTO；
- 通过 BI（Bar Induction）增强的 $\mathrm{ACA}_0 + \mathrm{BI}$。

## 4. 与递归对比

每次 $\psi$ 的"折叠"都把不可数 $\alpha$（在 $C(\alpha)$ 中可见）压回到可数。这种"主参数 vs 折叠值"的范式在所有后续 OCF 中保留。

## 5. 项的递归记号与比较算法

为把 ψ-OCF 放入 FGH，需要把它的项写为递归字符串系统并定义良序比较。

### 5.1 项集

递归生成符号 $\{0, \Omega, \oplus, D\}$ 上的有限字符串集 $T$（PDF §16.2 定义 16.1）：

- $0, \Omega \in T$；
- $s \in T \Rightarrow D(s) \in T$；
- $s \in T \Rightarrow \Omega \oplus s \in T$；
- $s, t \in T \Rightarrow D(s) \oplus t \in T$。

主项子集 $PT \subset T$（定义 16.2）：

- $\Omega \in PT$；
- $s \in T \Rightarrow D(s) \in PT$。

直观：$D(\cdot)$ 对应折叠 $\psi(\cdot)$，$\oplus$ 对应序数加法，$\Omega$ 是基底，$0$ 是零。

### 5.2 Cantor 范式比较算法（递归 $<$ 关系）

在 $s, t \in T$ 上递归定义 $s < t$（PDF §16.2 定义 16.3）：

1. 若 $t = 0$：$s < t$ 不成立。
2. 否则 $t \neq 0$：
   - 若 $s = 0$：$s < t$ 成立。
   - 若 $s = \Omega$：$s < t$ 当且仅当存在 $u \in T$ 使 $t = \Omega \oplus u$（即 $t$ 以 $\Omega \oplus \cdots$ 起头）。
   - 若 $s = D(s_0)$：
     - 若 $t = \Omega$：不成立；
     - 若 $t = D(t_0)$：$s < t$ 当且仅当 $s_0 < t_0$；
     - 若 $t = \Omega \oplus u$：成立；
     - 若 $t = D(t_0) \oplus u$：$s < t$ 当且仅当 $(s_0 < t_0)$ 或 $(s_0 = t_0 \land 0 < u)$（首主项相等则比较余项）。
   - 若 $s = \Omega \oplus s_1$：
     - 若 $t = \Omega \oplus t_1$：$s < t$ 当且仅当 $s_1 < t_1$；
     - 若 $t = D(t_0) \oplus u$：不成立（$\Omega$ 起头大于 $D(\cdot)$ 起头）；
     - 若 $t = D(t_0)$ 或 $t = \Omega$：不成立。
   - 若 $s = D(s_0) \oplus s_1$：
     - 与 $t$ 形态匹配后递归比较：先比较首主项 ($D(s_0)$ vs $t$ 的首主项)，相等则比较 $s_1$ 与 $t$ 的余项。

### 5.3 标准 Cantor 范式表示

任意 $\alpha < \varepsilon_{\Omega+1}$ 都可化为唯一的（迭代）Cantor 标准型：

$$\alpha = \omega^{\alpha_0}\cdot c_0 + \omega^{\alpha_1}\cdot c_1 + \cdots + \omega^{\alpha_k}\cdot c_k,\quad \alpha_0 > \alpha_1 > \cdots > \alpha_k$$

其中各 $\alpha_i$ 也以同样方式分解。涉及 $\Omega$ 时把 $\Omega$ 视为新基底。比较两 Cantor 范式时**字典序逐位比较指数**即可。

### 5.4 良基性

$T$ 上的 $<$ 关系是良基的；该良基性的形式证明需要 PTO 至少 $= \mathrm{PTO}(\mathrm{KP}\omega) = \psi(\varepsilon_{\Omega+1}) = $ Bachmann-Howard 序数。

### 5.5 与 FGH 的接口

把项 $t \in T$ 解释为序数 $|t| < \psi(\varepsilon_{\Omega+1})$，则 $f_\alpha$ / $H_\alpha$ 的基本列即由 $t$ 的递归基本列给出；折叠规则 $\psi(\alpha + \Omega)[n+1] = \psi(\alpha + \psi(\alpha+\Omega)[n])$ 给出 $\Omega$ 在记号中的展开。

### 5.6 标准形与良基性的形式定义（PDF §16.2，定义 16.4–16.6）

$T$ 上的 $<$ 只是全序而非良序。把 $<$ 限制到下面定义的递归子集 $OT \subset T$ 才得到严格良序。

**定义 16.4（二元关系 $\triangleleft$，用于刻画“参数足够小”）**：在 $(s, t) \in T \times T$ 上递归定义 $s \triangleleft t$：

- 若 $s \in \{0, \Omega\}$，则 $s \triangleleft t$ 为真。
- 若存在 $s' \in T$ 使 $s = D(s')$，则 $s \triangleleft t$ 当且仅当 $s' \triangleleft t$ 且 $s' < t$。
- 若存在 $(s_1, s_2) \in PT \times T$ 使 $s = s_1 \oplus s_2$，则 $s \triangleleft t$ 当且仅当 $s_1 \triangleleft t$ 且 $s_2 \triangleleft t$。

**定义 16.5（标准形集合 $OT$）**：

- $0, \Omega \in OT$。
- 对任意 $s \in T$，若 $s \triangleleft s$，则 $D(s) \in OT$。
- 对整数 $m \ge 2$ 与 $(s_i)_{i=1}^m \in (OT \cap PT)^m$，若该列关于 $<$ **非严格递减**（即 $s_{i+1} \le s_i$），则 $s_1 \oplus \cdots \oplus s_m \in OT$。

属于 $OT$ 的项称为**标准形**。

**定义 16.6（解释映射 $o : T \to \mathrm{On}$）**：递归定义

$$o(0) = 0, \quad o(\Omega) = \omega_1, \quad o(D(s')) = \psi(o(s')), \quad o(s_1 \oplus s_2) = o(s_1) + o(s_2).$$

**定理**：对任意 $s, t \in OT$，$s < t \iff o(s) \in o(t)$。$\in$ 良基蕴含 $<$ 在 $OT$ 上良基，故 $(OT, <)$ 是与 Bachmann ψ 配套的递归序数记号系统，$\mathrm{otype}(OT, <) = \psi(\varepsilon_{\Omega+1}) = \mathrm{BHO}$。

