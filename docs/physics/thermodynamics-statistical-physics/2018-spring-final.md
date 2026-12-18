---
title: "2018 年春季学期热力学与统计物理（A）期末试卷"
---

# 2018 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2018-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2018-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-2.pdf)

</div>

【答题中可能用到的数学关系：

$$
\begin{gathered}
\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d} x=\sqrt{\pi/a}\,;\qquad\int_0^{\infty}x^2\mathrm{e}^{-x^2}\,\mathrm{d} x=\sqrt{\pi}/4\,;\\
\int_0^{\infty}\frac{x^{p-1} }{\mathrm{e}^x-1}\,\mathrm{d} x=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1} }{\mathrm{e}^x+1}\,\mathrm{d} x=\Bigl(1-\frac{1}{2^{p-1} }\Bigr)\Gamma(p)\zeta(p),
\end{gathered}
$$

其中 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1)=p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1)=p!$；$\Gamma(1/2)=\sqrt{\pi}$。$\zeta(p)=\sum_{n=1}^{\infty}n^{-p}$ 是黎曼 $\zeta$ 函数。$\zeta(3/2)\simeq2.612$，$\zeta(2)=\pi^2/6$，$\zeta(5/2)\simeq1.3415$，$\zeta(3)\simeq1.202$，$\zeta(4)=\pi^4/90$。】

1. 某一系统由 $N$ 个无相互作用的粒子组成，每个粒子可能的能级是 $\varepsilon_l=l\varepsilon$。其中 $\varepsilon>0$ 是常数，$l=0,1,2,\cdots$ 为角动量量子数。第 $l$ 个能级的简并度为 $2l+1$。

   1. 求单粒子配分函数。（8分）

   2. 求内能 $U$，并写出低温和高温极限。（6分）

   3. 求低温和高温极限下的熵。（6分）

2. 位于 $\mathbf{r}=(x,y,z)$ 处、动量为 $\mathbf{p}=(p_x,p_y,p_z)$ 的带电粒子在磁场中的能量为

   $$
   \varepsilon=\frac{(p_x-By/2)^2+(p_y+eBx/2)^2+p_z^2}{2m}-\mu B,
   $$

   （式中第一项原文如此）其中 $m$、$e$ 和 $B$ 分别是粒子质量、电荷和磁场强度。$\mu$ 是粒子的磁矩，可能取值为 $\pm\mu_0$。体积为 $V$ 的容器里有 $N$ 个这样的粒子，粒子之间的相互作用可以忽略，系统的温度为 $T$。

   1. 求体系的自由能。（10分）

   2. 求体系的压强。（3分）

   3. 求该体系的能量涨落。（7分）

3. 极端相对论电子的能谱近似为 $\varepsilon(\mathbf{p})=c|\mathbf{p}|$，其中 $c$ 为光速，$\mathbf{p}$ 是电子动量。电子密度为 $n$，不考虑电子之间的相互作用。

   1. 求费米能 $\varepsilon_F$。（6分）

   2. 求低温（$k_BT\ll\varepsilon_F$）时化学势和温度的关系，准确到温度的平方项。（7分）

   3. 求低温下系统的等容热容，准确到最低阶非零项。（7分）

4. 处于旋转约束势阱中的二维玻色子的有效能量为

   $$
   \varepsilon(\mathbf{r},\mathbf{p})=\mathbf{p}^2/(2m)+V(|\mathbf{r}|),
   $$

   $V(r)$ 是粒子感受到的有效约束势，

   $$
   V(r)=\frac12m(\omega^2-\Omega^2)r^2+\frac{kr^4}{4}\text{。}
   $$

   其中 $\mathbf{p}$、$\mathbf{r}$ 和 $m$ 分别是原子动量、位置和质量，$k>0$ 是一个小的常数。旋转频率 $\Omega$ 大于势阱的约束频率 $\omega$。在这种情况下原子主要集中在一个环上而不是势阱中心。粒子之间的相互作用很弱，可以忽略不计。

   1. 求发生玻色—爱因斯坦凝聚时体系的化学势。（5分）

   2. 求系统的单粒子态密度。（8分）

   3. 实验上能达到的最低温度为 $T$，求可以发生玻色—爱因斯坦凝聚时系统最少有多少个粒子？假设 $k_BT\ll m^2(\Omega^2-\omega^2)^2/k$。（7分）

5. 考虑如下“一维冰”问题：在一个圆上等间隔地摆放 $N$ 个氧原子。这些氧原子把圆分割成 $N$ 个区间，每个区间里有两个氢原子。一个区间里的两个氢原子可以和该区间两端的任一氧原子结合。它们可以和同一个氧原子结合，这样形成的一个“水分子”能量为 $\varepsilon_1$。它们也可以和不同的氧原子结合，这样形成的一个“水分子”能量为 $\varepsilon_2\,(>\varepsilon_1)$。每个氧原子必须且只能和两个氢原子结合；氢原子之间可以分辨，并且它们只会和所在区间两端的氧原子结合，不会跨越到其它区间和别的氧原子结合。

   1. 不考虑其它相互作用，请写出系统可能的能量以及简并度。（6分）

   2. 求温度为 $T$ 时系统的正则配分函数。（4分）

   3. 在热力学极限下，即 $N\to\infty$，求每个“水分子”的平均能量和温度的关系。（5分）

   4. 改变温度时，这个体系能否会发生相变？如果会的话，请定出相变温度和潜热。（5分）
