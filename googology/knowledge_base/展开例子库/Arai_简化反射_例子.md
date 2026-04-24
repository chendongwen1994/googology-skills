# Arai 简化反射 OCF 例子

## 1. 目标

简化 Stegert 庞大的实例分类，仅保留递归骨架；
适用 $\Pi_n$-反射 KP 系统。

## 2. 关键简化

- 去掉模型论结构 $\langle V_{\kappa,\sigma}; \in; \vec{D}\rangle$；
- 用纯递归"反射等级 $h(\pi)$"标注每个折叠点；
- $\psi^h_\pi(\alpha)$ 通过 $h$ 控制可达 $\Pi_n$ 反射深度。

## 3. 强度

与 Stegert 等价但项树更小，便于切割消除证明编排。

## 4. 例

PTO(KP+Π_n-Refl) 由 $\psi_\Omega(\varepsilon_{K_n+1})$ 类项给出，其中 $K_n$ = 最小 $\Pi_n$-不可描述。

## 5. 关键技术细节

- 工作于 ZFLKN = ZFL + ∃K（K 是 $\Pi^1_{N-2}$-不可描述, $N \ge 3$ 固定）；$K$ 取最小 $\Pi^1_{N-2}$-不可描述基数；
- $\Lambda := \varepsilon(K) = \varepsilon_{K+1}$；参数 $a < \Lambda$；序数序列 $\vec\xi = (\xi_2,\dots,\xi_{N-1})$ 满足 $\xi_i < \varepsilon(\Lambda)$；
- Mahlo 类 $Mh^a_k(\xi)$（$2 \le k < N$）：$\pi \in Mh^a_k(\xi)$ iff $\{\pi,a\} \cup K(\xi) \subset \mathcal{H}_a(\pi)$ 且 $\forall \vec\nu < \xi\,(K(\vec\nu) \subset \mathcal{H}_a(\pi) \Rightarrow \pi \in M_k(Mh^a_k(\vec\nu)))$；
- Skolem 壳 $\mathcal{H}_a(X)$：含 $\{0,K\}\cup X$，对 $+,\omega^\cdot,\phi,\Omega_\cdot,\psi$ 闭包；$\Lambda_0(\xi)=\xi$，$\Lambda_{i+1}(\xi)=\Lambda^{\Lambda_i(\xi)}$；$M_{2+i}(A)$：$A\cap\alpha$ 在 $\alpha$ 中 $\Pi^1_i$-不可描述；
- 折叠：$\psi^{\vec\xi}_\pi(a) := \min\{\kappa \in Mh^a_2(\vec\xi) \cap \pi : \mathcal{H}_a(\kappa)\cap\pi \subset \kappa,\ K(\vec\xi)\cup\{\pi,a\}\subset\mathcal{H}_a(\kappa)\}$；
- 不可约性：$\forall i<N-1,\forall k>0\,(\xi_i>0 \Rightarrow Tl(\xi_i) \ge \Lambda_k(\xi_{i+k}+1))$，配合字典序 $<_{lx,k}$ 给出比较算法。

