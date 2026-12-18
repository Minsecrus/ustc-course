---
title: "2025 年春季学期热力学与统计物理（A）期末试卷"
---

# 2025 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2025-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-final.pdf)

</div>

【答题中可能用到的数学关系：

$$
\begin{aligned}
&\ln N! \simeq N \ln N - N &
&(1+x)^{\alpha} = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2} x^2 + \cdots \\
&\int_{0}^{\infty} x^{p-1} e^{-x} \,\mathrm{d} x = \Gamma(p) &
&\int_{0}^{\infty} x^{p} e^{-x^2} \,\mathrm{d} x = \frac{1}{2} \Gamma\!\left(\frac{p+1}{2}\right) \\
&\int_{0}^{\infty} \frac{x^{\nu-1} }{\frac{1}{\lambda} e^{x} - 1} \,\mathrm{d} x = \Gamma(\nu) F_{\nu}(\lambda) &
&\text{其中：}\quad F_{\nu}(\lambda) = \sum_{l=1}^{\infty} \frac{\lambda^{l} }{l^{\nu} }
\end{aligned}
$$

上面的 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1) = p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1) = p!$；$\Gamma(1/2) = \sqrt{\pi}$。】

1. 氢分子的转动能级 $\varepsilon_l = l(l+1)k_B\Theta_r$，$\Theta_r \simeq 88\,\mathrm{K}$。由于核自旋的全同性，当 $l$ 为偶数时，简并度为 $(2l+1)$，这种氢分子称为仲氢；当 $l$ 为奇数时，简并度为 $3(2l+1)$，这种氢分子称为正氢。正常情况下，正氢分子之间可以很快达到平衡，仲氢分子之间也可以很快达到平衡，但是正氢和仲氢之间转换非常缓慢，需要很长时间才能达到真正的平衡态。不考虑相互作用的影响。

   1. 求常温（可以当成是远高于 $\Theta_r$）下，一摩尔完全平衡的氢气中正氢摩尔数 $N_o$ 和仲氢的摩尔数 $N_p$。

   2. 把一摩尔氢气从常温常压下开始降温并液化。降温过程比较快，正氢和仲氢的摩尔数仍然是室温时的 $N_o$ 和 $N_p$。求刚刚液化时氢分子旋转自由度对内能的贡献。已知常压下，氢的沸点 $T_b = 20\,\mathrm{K}$。

   3. 保持温度为 $T_b$，旋转自由度慢慢达到真正的平衡态。求这个过程一摩尔氢释放的热量（即自旋自由度的内能变化）。这些热量可以使多少摩尔液氢气化？已知氢的气化潜热 $L = 0.45\,\mathrm{kJ/mol}$，$N_A k_B \Theta_r = 0.73\,\mathrm{kJ}$，$N_A$ 是阿伏伽德罗常数。

2. 有 $N$ 个无相互作用、可以分辨的粒子处在一维谐振子势中，每个粒子可能能量 $(n+1/2)\hbar\omega$，其中 $n = 0, 1, 2, \cdots$ 是量子数，$\omega$ 为常数，每个能量的简并度均为 $1$。系统温度为 $T$。

   1. 求系统平均能量 $U$。

   2. 求保持 $\omega$ 不变时系统的热容。

   3. 求能量的涨落 $\overline{\Delta E^2}$。

   4. 求能量的三阶矩，即 $\overline{\Delta E^3}$。

3. 用简化的硬球势模型讨论非理想气体的方程。假设原子作用力程为 $a$，把体积为 $V$ 的空间均匀分为 $V/a^3$ 个小格子，每个格子体积为 $a^3$。原子可以处在不同格子里，在小格子内可以当作是自由的经典粒子，但是每个格子里最多只有一个原子。

   1. 求温度为 $T$ 时，每个格子内粒子的单粒子配分函数 $z(T)$。

   2. 当系统中有 $N$ 个粒子时，求系统的配分函数 $Z(N, T, V)$。

   3. 同上一小题，求系统的压强 $p$。

   4. 证明当 $N a^3 \ll V$ 时状态方程可以写成 $p(V - N a^3/2) = N k_B T$。

4. 利用 Stoner 模型解释金属中电子自发磁化现象。在平均场近似下，动量为 $\mathbf{p}$、自旋为 $\sigma$ 的电子能量为

   $$
   \varepsilon_{\sigma}(\mathbf{p}) = \frac{\mathbf{p}^2}{2m} + I \frac{N_{-\sigma} }{N}
   $$

   $m$ 为电子质量，$\sigma = \pm 1$ 代表自旋方向，$I > 0$ 则是交换作用强度。自旋为 $\sigma$ 的电子数密度是 $N_{\sigma}$，取电子自旋磁矩为 $1$，则 $M = (N_{+1} - N_{-1})$ 是系统的磁矩密度。总电子数密度 $N = N_{+1} + N_{-1}$ 是一个常数，并且 $N$ 很大，可以把温度近似为 $0\,\mathrm{K}$。

   1. $I = 0$ 时系统的自发磁矩为零，求此时单位体积里电子的费米能量 $\varepsilon_F$ 和总能量。

   2. 求 $I \neq 0$ 时单位体积下电子总能量和总磁矩 $M$ 之间的关系。

   3. 求系统有自发磁矩的条件。

5. 讨论 $d$ 维空间里自由粒子的玻色-爱因斯坦凝聚（BEC）。$d$ 维单位“体积”里粒子单粒子态密度 $g(\varepsilon) = C_d \varepsilon^{d/2 - 1}$，$C_d$ 为常数。

   1. 计算温度为 $T$，化学势为 $\mu$ 且不发生 BEC 时系统的粒子数密度和内能密度。

   2. 假设系统的粒子数密度为 $N$，求发生 BEC 的温度 $T_c$。

   3. 能够发生 BEC 的维度 $d$ 需要满足什么条件？

   4. 在 $T = T_c$ 时，BEC 前后等容热容发生变化的 $d$ 需要满足什么条件？
