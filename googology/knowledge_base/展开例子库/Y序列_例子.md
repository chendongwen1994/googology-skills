# Y 序列 — LPrSS / HPrSS / 0-Y / Y 展开例子

本文件汇总从 LPrSS 起到 Y 序列各阶展开节点与 OCF 对照。

## 1. LPrSS 展开示例

考察 $LPrSS(1,4,6,4)$：
- 末项 $a_4=4$，坏根 $a_1=1$，好部空，坏部 $1,4,6$，阶差 $d=4-1=3$，每次复制坏部各项 $+2$。

展开为
$$LPrSS(1,4,6,3,6,8,5,8,10,\dots)$$

LPrSS 阶差序列 $S_1=(1,3,2,3)$。

### LPrSS 强度
$$LPrSS(1,\omega)=\varphi(\omega,0)=\psi(\Omega^\omega)$$

## 2. HPrSS 展开示例

考察 $HPrSS(1,4,3,5)$：
- 阶差序列 $S_1=(1,3,2,2)$。原序列末项祖先项的阶差为 $S_{1,3}=2$ 与 $S_{1,1}=1$。阶差末项真正父项 = $1$，即根元素。
- 坏部 $(3,2,2)$ 加上对应左/右腿。

展开为
$$HPrSS(1,4,3,4,7,6,7,10,9,10,\dots)$$

### HPrSS 强度（关键节点）
$$\begin{aligned}
HPrSS(1,3,4,6) &= \varepsilon_{\varepsilon_0}\\
HPrSS(1,3,5) &= \zeta_0=\varphi(2,0)\\
HPrSS(1,3,5,3,5) &= \zeta_1\\
HPrSS(1,3,5,4) &= \zeta_\omega\\
HPrSS(1,3,5,5) &= \eta_0=\varphi(3,0)\\
HPrSS(1,3,5,5,5) &= \varphi(4,0)\\
HPrSS(1,3,5,6) &= \varphi(\omega,0)=\psi(\Omega^\omega)\\
HPrSS(1,3,5,7) &= \psi(\Omega^\Omega)\\
HPrSS(1,4) &= \psi(\psi_1(0))\\
HPrSS(1,4,4) &= \psi(\psi_1(1))\\
HPrSS(1,4,7) &= \psi(\Omega_2)\\
HPrSS(1,5) &= \psi(\psi_2(0))\\
HPrSS(1,5,9) &= \psi(\Omega_3)\\
HPrSS(1,n+3) &= \psi(\psi_n(0))\\
HPrSS(1,\omega) &= \psi(\Omega_\omega)
\end{aligned}$$

## 3. 0-Y 展开示例

考察 $0\text{-}Y(1,4,10,13)$：
- $S_1=(1,3,6,3)$，$S_2=(1,2,3,2)$。$S_2$ 末项与父项差为 1，停止递推。
- 山脉图根元素 $S_{2,1}=1$，坏部 $= S_2$ 中根元素右边的 $(2,3,2)$ 及对应左/右腿。

展开后山脉图自上而下、自左向右还原表达式。

### 0-Y 强度（与 HPrSS 对照）
$$\begin{aligned}
0\text{-}Y(1,3,6) &= HPrSS(1,4) = \psi(\psi_1(0))\\
0\text{-}Y(1,3,6,4) &= HPrSS(1,4,3,6,4) = \psi(\psi_1(0)\cdot\omega)\\
0\text{-}Y(1,3,6,5) &= HPrSS(1,4,3,6,5) = \psi(\psi_1(0)\cdot\Omega)\\
0\text{-}Y(1,3,6,6) &= HPrSS(1,4,4) = \psi(\psi_1(1))\\
0\text{-}Y(1,3,6,7) &= HPrSS(1,4,5) = \psi(\psi_1(\omega))\\
0\text{-}Y(1,3,6,8) &= HPrSS(1,4,6) = \psi(\psi_1(\Omega))
\end{aligned}$$

## 4. Y 序列展开（与 0-Y 对照）

### 4.1 ε / ζ / η 区
$$\begin{aligned}
Y(1,2,4) &= 0\text{-}Y(1,3) = \varepsilon_0\\
Y(1,2,4,1) &= \varepsilon_0+1\\
Y(1,2,4,1,2) &= \varepsilon_0+\omega\\
Y(1,2,4,1,2,4) &= \varepsilon_0\cdot 2\\
Y(1,2,4,2) &= \omega^{\varepsilon_0+1}\\
Y(1,2,4,2,4) &= \omega^{\varepsilon_0\cdot 2}\\
Y(1,2,4,3) &= \omega^{\omega^{\varepsilon_0+1}}\\
Y(1,2,4,4) &= \varepsilon_1\\
Y(1,2,4,4,4) &= \varepsilon_2\\
Y(1,2,4,5) &= \varepsilon_\omega\\
Y(1,2,4,5,4) &= \varepsilon_{\omega+1}\\
Y(1,2,4,5,5) &= \varepsilon_{\omega^2}\\
Y(1,2,4,5,6) &= \varepsilon_{\omega^\omega}\\
Y(1,2,4,5,7) &= \varepsilon_{\varepsilon_0}\\
Y(1,2,4,5,7,8,10) &= \varepsilon_{\varepsilon_{\varepsilon_0}}\\
Y(1,2,4,6) &= \zeta_0\\
Y(1,2,4,6,4,6) &= \zeta_1\\
Y(1,2,4,6,5) &= \zeta_\omega\\
Y(1,2,4,6,6) &= \eta_0\\
Y(1,2,4,6,6,5) &= \eta_\omega
\end{aligned}$$

### 4.2 ζ_0 域
$$\begin{aligned}
Y(1,2,4,6,2) &= \omega^{\zeta_0+1}\\
Y(1,2,4,6,4) &= \varepsilon_{\zeta_0+1}\\
Y(1,2,4,6,4,5,7) &= \varepsilon_{\zeta_0+\varepsilon_0}\\
Y(1,2,4,6,4,6,4,6) &= \zeta_2\\
Y(1,2,4,6,5,7) &= \zeta_{\varepsilon_0}\\
Y(1,2,4,6,5,7,9) &= \zeta_{\zeta_0}
\end{aligned}$$

## 5. Y(1,3,4,3) 提升示例

$Y(1,3,4,3)$ 中 4 的提升真正给出 $\omega$ 行结构对角化能力：父项行标 = $\omega$，4 在被提升时 $3,4\to 5,9\to 9,18\to\cdots$，对应 TBMS 主行数的强对角化。

### 与同形 BMS 对照
- $Y(1,3,4,2,5,7,5)$、$Y(1,3,4,2,5,8,10)$ 的被提升项父项均为 2，对应 BMS 的 $(0,0,0)(1,1,1)(2,1,0)$。
- 唯独 $Y(1,3,4,3)$ 的被提升项父项就是它前一项 3，**无法**对应到任何平凡 BMS 父项关系。这是 Y 系列独立于 BMS 的本质提升。
