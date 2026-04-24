# Feferman θ 例子

## 1. 定义

Feferman 的 $\theta$ 函数是多元 Veblen 推广。两类版本：

- **二元** $\theta\alpha\beta = \varphi\alpha\beta$（即标准 Veblen）；
- **多元 / 不可数版**：$\theta_\alpha\beta$ 在 $\alpha$ 含 $\Omega$ 时给出超 $\Gamma_0$ 序数。

## 2. 关键值

- $\theta_0 0 = 1$；$\theta_1 0 = \omega$；$\theta_2 0 = \varepsilon_0$；
- $\theta_\Omega 0 = \Gamma_0$；
- $\theta_{\Omega^\omega} 0 = \mathrm{PTO}(\Pi^1_1\text{-CA}_0)$；
- $\theta_{\varepsilon_{\Omega+1}} 0 = $ Bachmann-Howard 序数。

## 3. 与 ψ 的关系

- $\theta_\alpha \beta \approx \psi(\Omega^\alpha \cdot \beta)$ 在合适的范围内；
- $\theta$ 偏向函数式书写（多 Veblen 谱），$\psi$ 偏向折叠式；
- 比较算法：$\theta\alpha\beta < \theta\gamma\delta$ 通过 $(\alpha,\beta)$ 与 $(\gamma,\delta)$ 的字典序及不动点判定。

## 4. 例

- $\theta\Omega 0 < \theta\Omega 1 < \cdots < \theta(\Omega+1)0 = \sup_n \theta\Omega n$；
- $\theta\Omega^2 0$ = 大 Veblen 序数。

## 5. 形式定义（PDF §16.4，定义 16.8）

**定义 16.8（Feferman θ 的集合论定义）**：对任意序数 $\alpha, \beta$，递归定义集合族 $(C_n(\alpha, \beta))_{n \in \omega}$、其并 $C(\alpha, \beta)$ 与序数 $\theta_\alpha(\beta)$：

$$C_0(\alpha, \beta) = \beta \cup \{0, \omega_1, \omega_2, \ldots, \omega_\omega\},$$

$$C_{n+1}(\alpha, \beta) = \{\gamma + \delta,\ \theta_\xi(\eta) \mid \gamma, \delta, \xi, \eta \in C_n(\alpha, \beta) \land \xi < \alpha\},$$

$$C(\alpha, \beta) = \bigcup_{n < \omega} C_n(\alpha, \beta),$$

$$\theta_\alpha(\beta) = \min \{\gamma \mid \gamma \notin C(\alpha, \gamma) \land \forall (\delta < \beta)\, (\theta_\alpha(\delta) < \gamma)\}.$$

**等价刻画（α-临界序数）**：序数 $\beta$ 是 $\alpha$-临界的，当且仅当它**不能**由下列元素构造得到：

1. 所有小于 $\beta$ 的序数；
2. 集合 $\{0, \omega_1, \omega_2, \ldots, \omega_\omega\}$ 中的所有序数；
3. 操作 $+$；
4. 对 $\xi < \alpha$ 应用 $\theta_\xi$。

则 $\theta_\alpha$ 即所有 $\alpha$-临界序数的**枚举函数**。

**与 Veblen 的关系**：对 $\alpha, \beta < \Gamma_0$，

$$\theta_\alpha(\beta) = \varphi_\alpha(\beta).$$

由于 $C_{n+1}$ 中施加了 $\xi \in C_n(\alpha, \beta)$ 的限制，使得 $\alpha < \omega_1$ 时 $\theta_{\Gamma_0}$ 不会用于计算 $C(\alpha, \beta)$。因此

$$\theta_{\omega_1}(0) = \Gamma_0, \qquad \varphi_{\omega_1}(0) = \omega_1.$$

由于 $C_0$ 包含 $\omega_1$，故 $\theta_{\omega_1}(0) = \Gamma_0$ 的取值可用于 $\omega_1$ 之上。该序数折叠函数的上确界为

$$\theta_{\varepsilon_{\Omega_\omega + 1}}(0) = \mathrm{TFBO}.$$

**Bachmann-Howard 序数**：$\theta_{\varepsilon_{\Omega+1}}(0) = \psi(\varepsilon_{\Omega+1}) = \mathrm{BHO}$，对应 $\mathrm{PTO}(\mathrm{ID}_1)$。
