# Setzer 不可达记号 例子

## 1. 思路

Setzer 把不可达 OCF 重铸为 Martin-Löf 类型论中的可计算项：
- $\psi_\pi(\alpha)$ 实现为类型论项；
- 项的"良基性"在类型论内可验证。

## 2. 应用

- 直接给出元胞自动机 / 总递归函数的"OCF 嵌入"；
- 为 KPi 等系统提供"程序提取 (program extraction)"。

## 3. 强度

与 Jäger OCF 等价，PTO(KPi)。

## 5. Setzer 不可达记号的形式化

§16.12 给出 I-型序数记号系统（I-OS）与 I-序数函数生成元（I-OFG），将不可达 OCF 重铸为可机械化的项系统：

- **I-OS 结构**：10-元组
$$\bigl(T_I,(T_i)_{i\in T_I},(\prec_i)_{i\in T_I\cup\{I\}},(\prec'_i)_{i\in T_I\cup\{I\}},\mathrm{length},k,L,\prec_L,\mathrm{level},\tilde k\bigr)$$
其中 $J:=T_I\cup\{I\}$，$T:=\bigcup_{i\in J}T_i$；满足公理 (I-OS1)–(I-OS10)：核心条款为
  - (I-OS1) $\mathrm{length}[k(r)]<\mathrm{length}(r)$；
  - (I-OS2) $k_i(r)\prec r$；
  - (I-OS3) $r\prec s\Rightarrow r\preceq k_i(s)\lor r\prec' s\lor \mathrm{level}(r)\prec\mathrm{level}(s)$；
  - (I-OS10) $A$ 在 $\prec$ 下良序 $\Rightarrow k^{-1}(A)$ $\prec'$-良序、$\tilde k^{-1}(A)$ $\prec_L$-良序。
- **I-OFG**：$O=(C,L,A,\tilde k')$ 基于基数（$C$ 为基数集合且其序型为正则基数 $\pi$）。对 $\kappa\in C$，递归同时定义 $\mathrm{eval}_\kappa(a)$、$C^n_\kappa(a)$、$\mathrm{NF}_\kappa(a)$：
$$C^0_\kappa(a):=(\kappa^-+1)\cup\bigl(\textstyle\bigcup(k'_\kappa(a)\cap O_\kappa)\bigr)\cup l'_\kappa(a)$$
$$C^{l+1}_\kappa(a):=C^l_\kappa(a)\cup\bigl\{\mathrm{eval}_\nu(b)\,\bigm|\,\kappa\simeq\nu,\,b\in\mathrm{Arg}_\nu,\,(\nu=\kappa\land b\prec' a)\lor\mathrm{level}'(b)\prec_{L'}\mathrm{level}'(a),\,k'(b)\subseteq C^l_\kappa(a),\,\mathrm{NF}_\nu(b)\bigr\}$$
$$\mathrm{eval}_\kappa(a):=\min\bigl(\{\alpha\mid\alpha\notin C_\kappa(a)\}\cup\{\kappa\}\bigr)$$
对 $\kappa=I$ 类似，但起始 $C^0_I(a):=\bigcup(k'_I(a)\cap O_I)\cup l'_I(a)$ 且 $\mathrm{eval}_I(a):=\min(\{\alpha\in C\mid\alpha\notin C_\kappa(a)\}\cup\{\Lambda\})$，$\Lambda:=\min\{\xi\mid C<\xi\}$。
- **可计算项 $T$**：归纳 $\kappa=I\lor(c\in T\cap\mathrm{Arg}_I,\kappa=\mathrm{eval}(c)),\,b\in\mathrm{NF}_\kappa,\,k'(b)\subseteq\mathrm{eval}[T]\Rightarrow b\in T$；从而 $\psi$-项的良基性内可验证。
- **强度**：I-OFG 的强度 $=\mathrm{PTO}(\mathrm{KPI})$（即对应一个不可达 universe 的 Martin-Löf 类型论 MLI）。
