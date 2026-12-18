---
title: "2021 年春季学期热力学与统计物理（A）期末试卷"
---

# 2021 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2021-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-final.pdf)

</div>

【答题中可能用到的数学关系和物理常数：

$$
\begin{gathered}
\int_0^{\infty}x^2e^{-x^2}dx=\frac{\sqrt{\pi} }{4}\,;\qquad\int_0^{\infty}e^{-x^2}dx=\frac{\sqrt{\pi} }{2}\,;\\
\int x^ne^{-x}dx=-\sum_{m=0}^{n}\frac{n!x^{n-m} }{(n-m)!}e^{-x}=-[x^n+nx^{n-1}+\cdots+n(n-1)\cdots2x+n!]e^{-x};\\
\int_0^{\infty}\frac{x^{p-1} }{e^x-1}dx=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1} }{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1} }\Bigr)\Gamma(p)\zeta(p),
\end{gathered}
$$

其中 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1)=p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1)=p!$；$\Gamma(1/2)=\sqrt{\pi}$。$\zeta(p)=\sum_{n=1}^{\infty}n^{-p}$ 是黎曼 $\zeta$ 函数。$\zeta(3/2)\simeq2.612$，$\zeta(2)=\pi^2/6$，$\zeta(5/2)\simeq1.3415$，$\zeta(3)\simeq1.202$，$\zeta(4)=\pi^4/90$。

Boltzmann 常数 $k_B=1.38\times10^{-23}$~J/K；电子质量 $m_e=9.1\times10^{-31}$~kg；光速 $c=3\times10^{8}$~m/s。】

1. 一高分子链可以看成是有 $N$ 个节的链条，每个节长度可以为 $a$ 或者 $b$。第 $i$ 个节的振动可以用频率为 $\omega_i$ 的简谐振子来描述，可能的能量为 $\varepsilon_{in}=(n_i+1/2)\hbar\omega_i$，$n_i=0,1,2,\cdots$ 为振动量子数。当节的长度为 $a$ 时 $\omega_i=\omega_a$，长度为 $b$ 时 $\omega_i=\omega_b$，且 $\omega_a>\omega_b$。系统温度为 $T$。

   1. 求系统的配分函数。

   2. 求此高分子链的平均长度 $L$ 和能量，并写出低温和高温极限。

   3. 求长度的涨落。

2. 利用下面模型理解磁陷阱蒸发降温：有 $N$ 个质量为 $m$ 的粒子被约束在二维磁陷阱里，位于 $\mathbf{r}=(x,y)$，动量为 $\mathbf{p}=(p_x,p_y)$ 的粒子能量为

   $$
   \varepsilon(\mathbf{r},\mathbf{p})=\frac{\mathbf{p}^2}{2m}+\frac{1}{2}m\omega^2\mathbf{r}^2,
   $$

   其中 $\omega$ 表征磁场约束强度。不考虑相互作用和全同性。

   1. 求单粒子的态密度。

   2. 系统原来的温度为 $T$，把磁陷阱约束减低，假设能量大于 $\varepsilon_m$ 的粒子脱离陷阱，其余粒子仍然留在陷阱里。求剩余的粒子数 $N'$。

   3. 恢复磁陷阱约束强度，剩余粒子重新达到平衡。假设恢复平衡过程系统总能量保持不变，求此时温度。

3. 由于相对论效应，物质和能量可以互相转换，因此在高温时需要考虑粒子和反粒子对的产生和湮灭。以电子和正电子为例，考虑相对论效应后，电子数 $N_e$ 和正电子数 $N_p$ 都不是确定的量，但是总电荷是确定的，即 $Q=-e(N_e-N_p)$ 是常数，其中 $-e$ 为电子电荷。正负电子都是自旋为 $1/2$ 的费米子。

   1. 假设正负电子单粒子能级为 $\varepsilon_l^i$，相应的简并度为 $\omega_l^i$，其中 $l$ 为能级指标，$i=e,p$ 分别代表电子和正电子。不考虑相互作用，求总能量为 $E$，电荷数为 $Q$ 时正负电子的最可几分布函数。

   2. 动量为 $\mathbf{p}$ 的正负电子的能量都是 $\varepsilon(\mathbf{p})=\sqrt{m_e^2c^4+c^2\mathbf{p}^2}\simeq m_ec^2+\frac{\mathbf{p}^2}{2m_e}$，其中 $m_e$ 为电子质量。在 $T=0$~K 时，体积为 $V$ 里的电荷 $Q=-eN$（$N>0$），求此时电子的化学势 $\mu_e$。

   3. 同第 2 小题，求低温下（$k_BT\ll m_ec^2$）正电子数密度。

   4. 在日常环境下，是否需要考虑正电子对系统的贡献？

4. 在半径为 $R$ 里的纳米环中心加上磁通量为 $\Phi$ 的磁场。电子在此纳米环里的本征态由角动量量子数 $l$ 描述，本征能量为

   $$
   E_l=\frac{\hbar^2(l+\Phi/\Phi_0)^2}{2m^*R^2},\quad l=0,\pm1,\pm2,\cdots,
   $$

   其中 $\Phi_0=h/e$ 为量子磁通，$m^*$ 为电子有效质量。环中电子数比较少，可以不考虑全同性。

   1. 请写出单粒子配分函数。

   2. 求每个电子的平均能量 $u$，并证明它是磁通 $\Phi$ 的周期函数。

   3. 每个电子对电流 $j$ 的贡献为 $2\pi R\frac{\partial u}{\partial\Phi}$，求低温和高温极限下电流和磁通的关系，并大体画出 $\Phi$--$j$ 曲线。

5. 研究铁磁系统时常常利用自旋波理论：假设 $T=0$~K 时，系统具有完全的铁磁序，所有粒子自旋都指向同一个方向，例如 $z$ 轴。对磁有序的偏离可以用元激发磁振子（magnon）来描述。磁振子可以看成是自旋为零的玻色子，并且其粒子数不守恒，化学势为零。没有外磁场时，低能下磁振子的色散关系为

   $$
   \varepsilon(\mathbf{p})=\alpha\mathbf{p}^2,
   $$

   其中 $\mathbf{p}$ 为动量，$\alpha>0$ 为常数。系统的磁矩大小可以表示成

   $$
   M=M_0-\gamma n,
   $$

   其中 $M_0$ 是最大磁矩，$n$ 为磁振子密度，$\gamma$ 为常数。

   1. 求低温下三维铁磁系统磁矩和温度的关系。

   2. 用这种方法得到的磁矩小于零时意味着系统的自发磁矩消失，变为顺磁相，系统不再有长程序。求三维铁磁系统的相变温度。

   3. 证明在自旋波理论下，有限温度下二维系统没有铁磁长程序。
