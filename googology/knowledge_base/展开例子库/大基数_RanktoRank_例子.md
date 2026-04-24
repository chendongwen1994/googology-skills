# 大基数 — Rank-to-Rank (I0–I3) 例子

## 1. 定义层级

设 $\lambda$ 是某个极限基数。

| 公理 | 内容 |
|---|---|
| **I3** | $\exists j: V_\lambda \to V_\lambda$ 非平凡（$j \neq \mathrm{id}$） |
| **I2** | I3 + 存在 $j: V \to M$, $V_\lambda \subseteq M$ |
| **I1** | $\exists j: V_{\lambda+1} \to V_{\lambda+1}$ 非平凡 |
| **I0** | $\exists j: L(V_{\lambda+1}) \to L(V_{\lambda+1})$, $\mathrm{crit}(j) < \lambda$ |

强度：$\mathrm{I0} > \mathrm{I1} > \mathrm{I2} > \mathrm{I3}$。

## 2. Kunen 边界

Kunen 1971: $\not\exists j: V_{\lambda+2} \to V_{\lambda+2}$ 非平凡（在 ZFC 下）。
故 I0–I3 是 ZFC 一致性边缘，I4（"$V_{\lambda+2}$"层）矛盾。

## 3. 性质

- $\lambda$ 必为极限可测；
- I3 临界点上有无穷多可测；
- I0 与决定性 $\mathrm{AD}^{L(\mathbb{R})}$ 类比："$L(V_{\lambda+1})$ 是 $L(\mathbb{R})$ 在 $\lambda$ 层的提升"。

## 4. 应用

- Woodin 终极 $L$ 程序需要 I0 类公理作为试金石；
- I0 蕴含 $L(V_{\lambda+1})$ 上的决定性；
- "完美套" / "几乎可测套" 等技术的发源。

## 5. Kunen 边界与等价定理（PDF §17.9, 书页 685）

- **定理 17.81**（Kunen 不可能性的强化）：(1) ZFC 下 $j: V\to M$ 非平凡 $\Rightarrow M\neq V$（Reinhardt 不存在）；(2) 不存在 $V_{\lambda+2}\to V_{\lambda+2}$ 的非平凡初等嵌入；(3) 若 $j: V\prec M$ 且 $\delta$ 是 $\mathrm{crit}(j)$ 之上最小满足 $j(\delta)=\delta$ 的序数，则 ${}^\delta j(\delta)\notin M$。

## 6. I3/I2/I1 等价及反射（PDF §17.9, 书页 685）

记 $I_k(\kappa,\delta)$ 为对应公理在见证 $(\kappa,\delta)$ 下成立。

- **定理 17.82**：以下等价：(1) $\exists j: V\prec M$, $\mathrm{crit}(j)=\kappa<\delta=j(\delta)$, $V_\delta\subseteq M$；(2) $\exists j: V_\delta\prec V_\delta$, $\mathrm{crit}(j)=\kappa$, 且 $R$ 在 $V_\delta$ 上良基 $\Rightarrow j^+(R)$ 良基。
- **定理 17.83**：$I_1(\kappa,\delta)\Rightarrow I_2(\kappa,\delta)$，且 $\kappa$ 上有正规超滤 $U$ 使 $\{\alpha<\kappa: I_2(\alpha,\delta)\}\in U$。
- **定理 17.84**：$I_2(\kappa,\delta)\Rightarrow I_3(\kappa,\delta)$，对应反射类似。
- **定理 17.85**：$j, k: V_\delta\prec V_\delta\Rightarrow j^+(k): V_\delta\prec V_\delta$ 且 $\mathrm{crit}(j^+(k))=j(\mathrm{crit}(k))$。

（I0 临界序列 $\langle\kappa_n\rangle$ 即 $\kappa_0=\mathrm{crit}(j), \kappa_{n+1}=j(\kappa_n)$，$\lambda=\sup_n\kappa_n$；详见 Laver、Woodin 关于 $L(V_{\lambda+1})$ 的工作。）

