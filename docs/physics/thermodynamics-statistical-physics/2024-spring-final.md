---
title: "2024 年春季学期热力学与统计物理（A）期末试卷"
---

# 2024 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2024-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-final.pdf)

</div>

【答题中可能用到的数学关系：

$$
\begin{aligned}
&\int_0^{\infty}x^{p-1}e^{-x}dx=\Gamma(p) &&\int_0^{\infty}x^{p}e^{-x^2}dx=\frac{1}{2}\Gamma\Bigl(\frac{p+1}{2}\Bigr)\\
&\int_0^{\infty}\frac{x^{p-1} }{e^x-1}dx=\Gamma(p)\zeta(p)\,; &&\int_0^{\infty}\frac{x^{p-1} }{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1} }\Bigr)\Gamma(p)\zeta(p)\,,\\
&\int_0^{\infty}\frac{x^{p}e^{x} }{(e^x+1)^2}dx=p\int_0^{\infty}\frac{x^{p-1} }{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1} }\Bigr)\Gamma(p+1)\zeta(p)\,,
\end{aligned}
$$

其中 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1)=p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1)=p!$；$\Gamma(1/2)=\sqrt{\pi}$。$\zeta(p)=\sum_{n=1}^{\infty}n^{-p}$ 是黎曼 $\zeta$ 函数。$\zeta(3/2)\simeq2.612$，$\zeta(2)=\pi^2/6$，$\zeta(5/2)\simeq1.3415$，$\zeta(3)\simeq1.202$，$\zeta(4)=\pi^4/90$，$\zeta(5)\simeq1.037$。】

1. 在强相对论极限下，无相互作用系统中动量为 $\mathbf{p}$ 的粒子能量为 $\varepsilon(\mathbf{p})=c|\mathbf{p}|$，式中 $c$ 为真空光速。系统的体积为 $V$，温度为 $T$，且不考虑粒子全同性。

   1. 求此系统的单粒子态密度。

   2. 求系统的内能和熵。

   3. 求系统的等容热容 $C_V$ 和等压热容 $C_p$。

2. 一个无序系统具有 $N$ 个粒子，每个粒子可以处在两个量子态上。第 $i$ 个粒子的两个量子态的能量分别为 $0$ 和 $\varepsilon_i(\varepsilon_i>0)$。不考虑粒子之间的相互作用和粒子的全同性。体系的温度为 $T$。

   1. 求系统的配分函数。

   2. 如果所有的 $\varepsilon_i$ 都等于 $\varepsilon$ 的话，求系统的平均能量和熵。

   3. 同上一小题，求系统的热容，并写出在高温和低温极限下热容和温度的关系。

   4. 当系统具有很大的无序时，可以假设这些 $\varepsilon_i$ 均匀的分布在 $0$ 到 $\varepsilon_M$（$\varepsilon_M\gg k_BT$）之间。求这种无序系统的热容。

3. 沿 $z$ 轴外加磁场 $\mathbf{B}=B\hat{e}_z$，在 $x-y$ 平面内电子运动的哈密顿量为

   $$
   h(\mathbf{r},\mathbf{p})=\frac{[\mathbf{p}+e\mathbf{A}(\mathbf{r})]^2}{2m}
   $$

   其中 $\mathbf{r}=(x,y,0)$、$\mathbf{p}=(p_x,p_y,0)$ 分别为电子的位置和动量，$m$ 和 $e$ 则分别是电子质量和电荷。$\mathbf{A}(\mathbf{r})$ 是磁矢势，满足 $\mathbf{B}=\nabla\times\mathbf{A}$。在强磁场下，电子运动的本征能级为 Landau 能级：$\varepsilon_n=(n+1/2)\hbar\omega_c$，其中 $n=0,1,2,3,\cdots$，$\omega_c=eB/m$ 为回旋频率。面积为 $A$ 的系统中每个 Landau 能级的简并度 $\Omega_L=ABe/h$，$h$ 为 Planck 常数。体系的温度取为 $0\,\mathrm{K}$。为简单起见，本题不考虑电子自旋对能量的影响，也不考虑自旋简并度。

   1. 求在没有外加磁场时，二维自由电子气的 Fermi 能 $\varepsilon_F$ 以及总能量 $U_0(N)$ 和电子数 $N$ 的关系。

   2. 加上很强的磁场，使得所有电子都处在 $n=0$ 的 Landau 能级上。求这种情况下电子数 $N$ 的范围，并求在此范围内系统总能量改变量 $\Delta U(N,B)=U(N,B)-U_0(N)$ 和电子数的关系。

   3. 证明当电子正好填满整数个 Landau 能级时，$\Delta U(N,B)=0$。

   4. 证明在保持磁场不变时，$\Delta U(N,B)$ 是电子数的周期函数，并求出 $\Delta U(N,B)$ 的表达式。

4. 体积为 $V$ 的容器中有 $N$ 个质量为 $m$ 的原子。在静止时，原子可以发射频率为 $\omega_0$ 的电磁波。容器外有一探测器，可以探测原子发出的电磁波。由于 Doppler 效应当原子沿 $x$ 方向运动速度为 $v_x$ 时，探测器监测到的频率 $\omega$ 为

   $$
   \frac{\omega-\omega_0}{\omega_0}=\frac{v_x}{c}
   $$

   其中 $c$ 是光速。体系的温度为 $T$。

   1. 求原子的单粒子配分函数。

   2. 求原子的速度分布。

   3. 求由于 Doppler 效应导致的频率展宽 $\Delta\omega^2$。

5. 体积为 $V$ 的光晶格中有 $N$ 个格点。自旋为零、质量为 $m$ 的玻色子在晶格中可以有两种状态：1) 被约束在某个格点上，此时能量为 $-\varepsilon$（$\varepsilon>0$），由于相互作用，一个格点上最多只能有一个粒子。2) 自由地在整个空间移动，此时粒子可以看成是自由粒子，色散关系为 $\varepsilon(\mathbf{p})=\mathbf{p}^2/(2m)$，其中 $\mathbf{p}$ 是粒子动量。不考虑其它相互作用，系统温度为 $T$。

   1. 假设系统的化学势为 $\mu$，求系统的巨配分函数的对数 $\ln\Xi$。可以保留积分表达式，不必求出具体的积分。

   2. 同上一小题，求处在格点上的粒子数。

   3. 求发生玻色－爱因斯坦凝聚的最低粒子密度。
