# Wilken-Weiermann θ 例子

## 1. 背景

Wilken 与 Weiermann 合作给出的 $\theta$ 系统，旨在：
- 不依赖不可数基数 $\Omega$，纯递归地定义 $\theta$；
- 与 Buchholz $\psi$ 等价，但项更"算法友好"。

## 2. 主要结构

- 引入"主参数 + 副参数"区分：$\theta_\alpha(\beta)$，$\alpha$ 控制不动点层级；
- 用"二元枚举"递归处理 $\alpha = \Omega^\xi$ 类参数。

## 3. 强度

可达 $\Gamma_0, \Phi_2(0), \mathrm{LVO}, \mathrm{SVO}$ 直至 Bachmann-Howard 序数。

## 4. 优点

- 比较算法可在 PRA 中证明终止；
- 与 Hardy 层级 / 慢增长层级有干净对应。

## 5. 关键构造（PDF §16.7，定义 16.11）

**定义 16.11（Wilken-Weiermann 的 $\bar\vartheta$）**：令 $\Omega_0 \in \{1\} \cup \{\varepsilon_\alpha\}$，$\Omega_1 > \Omega_0$ 不可数正则，$\Omega_{i+1}$ 为 $\Omega_i$ 后继基数，$\Omega_\omega = \sup_{i<\omega} \Omega_i$。对所有 $\beta \le \Omega_{i+1}$：

$$\Omega_i \cup \beta \subseteq \bar C_i(\alpha, \beta),$$

$$\xi, \eta \in \bar C_i(\alpha, \beta) \Rightarrow \xi + \eta \in \bar C_i(\alpha, \beta),$$

$$j \le i < \omega \land \xi \in \bar C_j(\xi, \Omega_{j+1}) \cap \bar C_i(\alpha, \beta) \cap \alpha \Rightarrow \bar\vartheta_j(\xi) \in \bar C_i(\alpha, \beta),$$

$$\bar\vartheta_i(\alpha) = \min\Bigl(\{\xi < \Omega_{i+1} \mid \alpha \in \bar C_i(\alpha, \xi) \land \bar C_i(\alpha, \xi) \cap \Omega_{i+1} \subseteq \xi\} \cup \{\Omega_{i+1}\}\Bigr).$$

注意约束 $\xi \in \bar C_j(\xi, \Omega_{j+1})$ 是 Wilken-Weiermann 系统的关键：$\xi$ 在它自身参数生成的封闭中可见，从而消除对 Bachmann 风格闭包的依赖。

### 嵌入与提升映射 $it_m^n / rt_m^n$

设 $n > 0$，定义嵌入 $it_m^n : \theta_{m+1}^n \to \varepsilon_{\Omega_{n-1}+1} \cap \mathrm{dom}(\bar\vartheta_m)$（$m$ 自 $n-1$ 降至 $0$）。设 $it_{n-1}^n, \ldots, it_{m+1}^n$ 已定义，令 $\alpha = \Delta + \eta < \theta_{m+1}^n$，其中 $\eta < \Omega_{m+1} \mid \Delta$，定义

$$it_m^n(\alpha) := \Xi' + \Delta' + \eta. \tag{16.95}$$

其中 $\Xi'$ 与 $\Delta'$ 按下述规则取：

- 若 $\Delta = 0$：$\Xi' := 0$，$\Delta' := 0$。
- 若 $\Delta > 0$：取 $\Delta =_{ANF} \Delta_1 + \cdots + \Delta_k$。若 $\Delta_1 = \Omega_{m+1}$，则 $\Xi := 0$；否则 $\Xi$ 为满足 $\vartheta_{m+1}^n(\Xi + \rho)$（$\rho < \Omega_{m+2} \mid \Xi$）的 $\Delta_1$ 之 $\Omega_{m+1}$-局部化首元。然后

$$\Xi' := it_{m+1}^n(\Xi). \tag{16.96}$$

设 $\xi_i$ 满足 $\Delta_i = \vartheta_{m+1}^n(\xi_i)$（$i = 1, \ldots, k$），令

$$\Delta'_i := \bar\vartheta_{m+1}\bigl(it_{m+1}^n(\xi_i)\bigr), \tag{16.97}$$

$$\Delta' := \begin{cases} \Delta'_1 + \cdots + \Delta'_k & \Xi = 0 \text{ or } \vartheta_{m+1}^n(\Xi) < \Delta_1, \ \Delta'_2 + \cdots + \Delta'_k & \text{else.} \end{cases} \tag{16.98}$$

定义 $it_m := \bigcup_{n > m} it_m^n : \theta_{m+1} \to \mathrm{dom}(\bar\vartheta_m)$。

**反向映射 $rt_m^n : \varepsilon_{\Omega_{n-1}+1} \cap \mathrm{dom}(\bar\vartheta_m) \to \theta_{m+1}^n$**：设 $\alpha = \Xi + \Delta + \eta$，$\eta < \Omega_{m+1} \mid \Delta < \Omega_{m+2} \mid \Xi$。$\Delta = 0$ 时 $\Delta' := 0$；否则 $\Delta =_{ANF} \Delta_1 + \cdots + \Delta_k$，取 $\xi_i$ 使 $\Delta_i = \bar\vartheta_{m+1}(\xi_i)$，

$$\Delta'_i := \vartheta_{m+1}^n\bigl(rt_{m+1}^n(\xi_i)\bigr), \quad \Delta' := \Delta'_1 + \cdots + \Delta'_k. \tag{16.99}$$

$$rt_m^n(\alpha) := \begin{cases} \Delta' + \eta & \Xi = 0, \ \vartheta_{m+1}^n\bigl(rt_{m+1}^n(\Xi)\bigr) + \Delta' + \eta & \text{else.} \end{cases} \tag{16.100}$$

定义 $rt_m := \bigcup_{n > m} rt_m^n$。$it_m$ 与 $rt_m$ 互逆，建立 Wilken 体系 $\theta$ 与 Wilken-Weiermann $\bar\vartheta$ 之间的同构。

### 子项概念 $\vartheta_{m+k}^n - \mathrm{Sub}_m^n$

对 $T_m^n$ 中的项 $\xi$，递归定义 $\vartheta_{m+k}^n - \mathrm{Sub}_m^n(\xi) \subseteq_{fin} [\Omega_{m+k}, \Omega_{m+k+1})$：

$$\vartheta_{m+k}^n - \mathrm{Sub}_m^n(\xi) := \emptyset \quad (\xi < \Omega_m), \tag{16.101}$$

$$\vartheta_{m+k}^n - \mathrm{Sub}_m^n(\xi) := \vartheta_{m+k}^n - \mathrm{Sub}_m^n(\zeta) \cup \vartheta_{m+k}^n - \mathrm{Sub}_m^n(\eta) \quad (\xi =_{NF} \zeta + \eta > \Omega_m), \tag{16.102}$$

$$\vartheta_{m+k}^n - \mathrm{Sub}_m^n(\xi) := \begin{cases} \{\xi\} \cup \vartheta_{m+k}^n - \mathrm{Sub}_m^n(\zeta), & l = k, \ \vartheta_{m+k}^n - \mathrm{Sub}_m^n(\zeta), & \text{else}, \end{cases} \quad (\xi = \vartheta_{m+l}^n(\zeta)). \tag{16.103}$$
