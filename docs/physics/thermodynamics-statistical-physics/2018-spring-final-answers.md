---
title: "2018 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2018 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2018-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2018-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-2.pdf)

</div>

【答题中可能用到的数学关系：

$$
\begin{gathered}
\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d} x=\sqrt{\pi/a}\,;\qquad\int_0^{\infty}x^2\mathrm{e}^{-x^2}\,\mathrm{d} x=\sqrt{\pi}/4\,;\\
\int_0^{\infty}\frac{x^{p-1} }{\mathrm{e}^x-1}\,\mathrm{d} x=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1} }{\mathrm{e}^x+1}\,\mathrm{d} x=\Bigl(1-\frac{1}{2^{p-1} }\Bigr)\Gamma(p)\zeta(p),
\end{gathered}
$$

其中 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1)=p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1)=p!$；$\Gamma(1/2)=\sqrt{\pi}$。$\zeta(p)=\sum_{n=1}^{\infty}n^{-p}$ 是黎曼 $\zeta$ 函数。$\zeta(3/2)\simeq2.612$，$\zeta(2)=\pi^2/6$，$\zeta(5/2)\simeq1.3415$，$\zeta(3)\simeq1.202$，$\zeta(4)=\pi^4/90$。】

1.

   1. 解法一：

      $$
      \begin{aligned}
      z&=\sum_{l=0}^{\infty}\omega_l\mathrm{e}^{-\beta\varepsilon_l}=\sum_l(2l+1)\mathrm{e}^{-l\beta\varepsilon}=2\sum_l l\mathrm{e}^{-l\beta\varepsilon}+\sum_l\mathrm{e}^{-l\beta\varepsilon}\\
      &=\Bigl[2x\partial_x\Bigl(\sum_l x^l\Bigr)+\sum_l x^l\Bigr]_{x=\mathrm{e}^{-\beta\varepsilon} }=\Bigl[\frac{2x}{(1-x)^2}+\frac{1}{1-x}\Bigr]_{x=\mathrm{e}^{-\beta\varepsilon} }\\
      &=\frac{1+\mathrm{e}^{-\beta\varepsilon} }{(1-\mathrm{e}^{-\beta\varepsilon})^2}
      \end{aligned}
      $$

      解法二：

      $$
      \begin{aligned}
      z&=\sum_{l=0}^{\infty}\omega_l\mathrm{e}^{-\beta\varepsilon_l}=\sum_l(2l+1)\mathrm{e}^{-l\beta\varepsilon}\\
      &\simeq\begin{cases}
      1+3\mathrm{e}^{-\beta\varepsilon} & \text{低温极限}\\[6pt]
      \displaystyle\int_0^{\infty}(2x+1)\mathrm{e}^{-x\beta\varepsilon}\,\mathrm{d} x=\frac{2}{(\beta\varepsilon)^2}+\frac{1}{\beta\varepsilon} & \text{高温极限}
      \end{cases}
      \end{aligned}
      $$

   2. 

   $$
   U=-N\frac{\partial\ln z}{\partial\beta}=N\varepsilon\frac{\mathrm{e}^{-\beta\varepsilon}(3+\mathrm{e}^{-\beta\varepsilon})}{1-\mathrm{e}^{-2\beta\varepsilon} }
   $$

      低温极限 $\mathrm{e}^{-\beta\varepsilon}\ll1$

      $$
      U=3N\varepsilon\mathrm{e}^{-\beta\varepsilon}
      $$

      高温极限 $\beta\varepsilon\ll1\to\mathrm{e}^{-\beta\varepsilon}\simeq1-\beta\varepsilon$

      $$
      U=2Nk_BT
      $$

      解法二：

      $$
      \begin{aligned}
      \ln z&\simeq\begin{cases}
      3\mathrm{e}^{-\beta\varepsilon} & \text{低温极限}\\
      \ln2-2\ln(\beta\varepsilon) &
      \end{cases}\\
      U&=-N\frac{\partial\ln z}{\partial\beta}\simeq\begin{cases}
      3N\varepsilon\mathrm{e}^{-\beta\varepsilon} & \text{低温极限}\\
      2Nk_BT & \text{高温极限}
      \end{cases}
      \end{aligned}
      $$

   3. 

   $$
   \begin{aligned}
   S&=k_B[N\ln z+\beta U]=Nk_B\Bigl[\ln(1+\mathrm{e}^{-\beta\varepsilon})-2\ln(1-\mathrm{e}^{-\beta\varepsilon})+\beta\varepsilon\mathrm{e}^{-\beta\varepsilon}\frac{(3+\mathrm{e}^{-\beta\varepsilon})}{1-\mathrm{e}^{-2\beta\varepsilon} }\Bigr]\\
   &=\begin{cases}
   3Nk_B(\beta\varepsilon+1)\mathrm{e}^{-\beta\varepsilon}\simeq3N(\varepsilon/T)\mathrm{e}^{-\varepsilon/(k_BT)} & \text{低温极限}\\[8pt]
   Nk_B\Bigl[2+\ln2\Bigl(\dfrac{k_BT}{\varepsilon}\Bigr)^2\Bigr]=Nk_B\Bigl[2+\ln2+2\ln\dfrac{k_BT}{\varepsilon}\Bigr] & \text{高温极限}
   \end{cases}
   \end{aligned}
   $$

      解法二：结果同上

2.

   1. 

   $$
   \begin{aligned}
   z&=\sum_\mu\int\mathrm{e}^{-\beta\varepsilon}\frac{\,\mathrm{d}^3\mathbf{r}\,\mathrm{d}^3\mathbf{p} }{h^3}\\
   &=\sum_\mu\int\mathrm{e}^{-\beta[(p_x-eBy/2)^2+(p_y+eBx/2)^2+p_z^2]/(2m)+\beta\mu B}\frac{\,\mathrm{d}^3\mathbf{r}\,\mathrm{d}^3\mathbf{p} }{h^3}\\
   &=\frac{\mathrm{e}^{\beta\mu_0B}+\mathrm{e}^{-\beta\mu_0B} }{h^3}\int\,\mathrm{d}^3\mathbf{r}\int_{-\infty}^{\infty}\mathrm{e}^{-\beta(p_x-eBy/2)^2/2m}\,\mathrm{d} p_x\\
   &\quad\times\int_{-\infty}^{\infty}\mathrm{e}^{-\beta(p_y+eBx/2)^2/2m}\,\mathrm{d} p_y\int_{-\infty}^{\infty}\mathrm{e}^{-\beta p_z^2/2m}\,\mathrm{d} p_z\\
   &=2V\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}\cosh(\beta\mu_0B)
   \end{aligned}
   $$

   2. 

   $$
   p=Nk_BT\frac{\partial\ln z}{\partial V}=\frac{Nk_BT}{V}
   $$

      （原卷印作 $p=Nk_BT\partial\frac{\ln z}{\partial V}=\frac{Nk_BT}{B}$，分母 $B$ 被红笔圈出并订正为 $V$。）

   3. 

   $$
   \begin{aligned}
   U&=-\frac{N\partial\ln z}{\partial\beta}=N\Bigl[\frac{3k_BT}{2}-\mu_0B\frac{\sinh\beta\mu_0B}{\cosh\beta\mu_0B}\Bigr]\\
   \Delta U^2&=N\frac{\partial^2\ln z}{\partial\beta^2}=-\frac{\partial U}{\partial\beta}\\
   &=N\Bigl[\frac{3k_B^2T^2}{2}+\frac{(\mu_0B)^2}{\cosh^2\beta\mu_0B}\Bigr]
   \end{aligned}
   $$

3.

   1. 单位体积里的态密度

      $$
      \begin{aligned}
      \Omega(\varepsilon)&=2\int\delta(\varepsilon-cp)\frac{\,\mathrm{d}^3x\,\mathrm{d}^3p}{h^3}=\frac{8\pi V}{h^3}\int\delta(\varepsilon-cp)p^2\,\mathrm{d} p=\frac{8\pi\varepsilon^2}{h^3c^3}\\
      &=\frac{\varepsilon^2}{\pi^2\hbar^3c^3}\\
      n&=\int_0^{\varepsilon_F}\Omega(\varepsilon)\,\mathrm{d}\varepsilon=\frac{\varepsilon_F^3}{3\pi^2\hbar^3c^3}\\
      \varepsilon_F&=c\hbar(3\pi^2n)^{1/3}
      \end{aligned}
      $$

   2. Sommerfeld 展开

      $$
      \begin{aligned}
      I&=\int g(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon=\int_0^{\mu}g(\varepsilon)\,\mathrm{d}\varepsilon-\int_0^{\mu}g(\varepsilon)[1-f(\varepsilon)]\,\mathrm{d}\varepsilon+\int_{\mu}^{\infty}g(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon\\
      &\simeq\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+\int_{\varepsilon_F}^{\mu}g(\varepsilon)\,\mathrm{d}\varepsilon+\int_0^{\infty}\frac{g(\mu+\Delta)-g(\mu-\Delta)}{\mathrm{e}^{\Delta/k_BT}+1}\,\mathrm{d}\varepsilon\\
      &\simeq\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+g(\varepsilon_F)(\mu-\varepsilon_F)+2g'(\varepsilon_F)(k_BT)^2\int_0^{\infty}\frac{x}{\mathrm{e}^x+1}\,\mathrm{d} x\\
      &=\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+g(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}g'(\varepsilon_F)(k_BT)^2
      \end{aligned}
      $$

      $$
      \begin{aligned}
      n&=\int\Omega(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon\\
      &\simeq\int_0^{\varepsilon_F}\Omega\,\mathrm{d}\varepsilon+\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}\Omega'(\varepsilon_F)(k_BT)^2\\
      &=n+\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}\Omega'(\varepsilon_F)(k_BT)^2\\
      \mu&\simeq\varepsilon_F-\frac{\pi^2}{6}\frac{\Omega'_F}{\Omega_F}(k_BT)^2=\varepsilon_F-\frac{\pi^2}{3}\frac{(k_BT)^2}{\varepsilon_F}
      \end{aligned}
      $$

   3. 

   $$
   \begin{aligned}
   U&=\bar{E}=\int\varepsilon\Omega f\,\mathrm{d}\varepsilon\\
   &\simeq\int_0^{\varepsilon_F}\varepsilon\Omega\,\mathrm{d}\varepsilon+\varepsilon_F\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}(\varepsilon\Omega)'\big|_{\varepsilon_F}(k_BT)^2\\
   &=\frac{\varepsilon_F^4}{4\pi^2\hbar^3c^3}+\frac{\pi^2}{6}\Omega(\varepsilon_F)(k_BT)^2\\
   C_v&=\frac{\partial U}{\partial T}=\frac{\pi^2}{3}\Omega(\varepsilon_F)k_B^2T
   \end{aligned}
   $$

4.

   1. 发生 BEC 时，化学势为能量的最低点，即动能为零、势能最小。

      $$
      \begin{aligned}
      0&=\partial_rV=m(\omega^2-\Omega^2)r+kr^3\\
      r_m^2&=\frac{m(\Omega^2-\omega^2)}{k}\\
      \mu&=E_m=V_m=V(r_m)\\
      &=\frac12m(\omega^2-\Omega^2)\frac{m(\Omega^2-\omega^2)}{k}+\frac{k}{4}\Bigl(\frac{m(\Omega^2-\omega^2)}{k}\Bigr)^2\\
      &=-\frac{m^2(\Omega^2-\omega^2)^2}{4k}
      \end{aligned}
      $$

   2. 

   $$
   \begin{aligned}
   V(r)&=V_m+\frac{k}{4}(r^2-r_m^2)^2\\
   g(\varepsilon)&=\int\delta\bigl[\varepsilon-V_m-p^2/2m-k(r^2-r_m^2)^2/4\bigr]\frac{\,\mathrm{d}^2r\,\mathrm{d}^2p}{h^2}\\
   &=\frac{m(2\pi)^2}{2h^2}\int\Theta\bigl[\varepsilon-V_m-k(r^2-r_m^2)^2/4\bigr]\,\mathrm{d} r^2
   \end{aligned}
   $$

      积分区间为 $r^2>0\,\&\&\,-2\sqrt{(\varepsilon-V_m)/k}\le r^2-r_m^2\le2\sqrt{(\varepsilon-V_m)/k}$，
      即 $\max\bigl(r_m^2-2\sqrt{(\varepsilon-V_m)/k},\,0\bigr)\le r^2\le r_m^2+2\sqrt{(\varepsilon-V_m)/k}$

      $$
      g(\varepsilon)=\frac{m}{2\hbar^2}\begin{cases}
      4\sqrt{(\varepsilon-V_m)/k} & \text{if }\varepsilon-V_m<|V_m|\to\varepsilon<0\\[6pt]
      r_m^2+2\sqrt{(\varepsilon-V_m)/k} & \text{if }\varepsilon-V_m>|V_m|\to\varepsilon>0
      \end{cases}
      $$

   3. 发生 BEC 时，体系处于激发态上的粒子数为

      $$
      \begin{aligned}
      N_{ex}&=\int g(\varepsilon)\frac{1}{\mathrm{e}^{\beta(\varepsilon-\mu)}-1}\,\mathrm{d}\varepsilon\\
      &=\int_{V_m}^{0}\frac{2m}{\hbar^2}\frac{\sqrt{(\varepsilon-V_m)/k} }{\mathrm{e}^{\beta(\varepsilon-V_m)}-1}\,\mathrm{d}\varepsilon+\int_0^{\infty}\frac{m}{4\hbar^2}\frac{r_m^2+2\sqrt{(\varepsilon-V_m)/k} }{\mathrm{e}^{\beta(\varepsilon-V_m)}-1}\,\mathrm{d}\varepsilon\\
      &=\frac{2m(k_BT)^{3/2} }{\hbar^2\sqrt{k} }\int_0^{\frac{|V_m|}{k_BT} }\frac{\sqrt{x} }{\mathrm{e}^x-1}\,\mathrm{d} x+\frac{2m(k_BT)^{3/2} }{\hbar^2\sqrt{k} }\int_{\frac{|V_m|}{k_BT} }^{\infty}\frac{\cdots}{\mathrm{e}^x-1}\,\mathrm{d} x\\
      &\simeq\frac{2m(k_BT)^{3/2} }{\hbar^2\sqrt{k} }\int_0^{\infty}\frac{\sqrt{x} }{\mathrm{e}^x-1}\,\mathrm{d} x=\frac{2m(k_BT)^{3/2} }{\hbar^2\sqrt{k} }\Gamma(3/2)\zeta(3/2)
      \end{aligned}
      $$

      要实现 BEC 的话要求 $N>N_{ex}$。

5.

   1. 考虑第 $1$ 和第 $2$ 两个氧原子之间的两个氢原子，如果它们都和第 $1$ 个氧原子结合的话，那么第 $2$ 个氧原子只能和 $2$、$3$ 两个氧原子之间的两个氢原子结合，其它依次类推。此时系统的能量为 $N\varepsilon_1$。同理如果第 $1$ 和第 $2$ 两个氧原子之间的两个氢原子都和第 $2$ 个氧原子结合的话，系统能量也为 $N\varepsilon_1$。

      如果 $1$、$2$ 两氧原子之间的两个氢原子分别和 $1$、$2$ 两氧原子结合的话，其他区间的两个氢原子也只能类似的结合。此时系统的能量为 $N\varepsilon_2$。两个氢原子和两个氧原子的结合方式有两种，因此此时系统的简并度为 $2^N$。

      因此系统可能能量为 $N\varepsilon_1$，简并度为 $2$；或者 $N\varepsilon_2$，简并度为 $2^N$。

   2. 

   $$
   \begin{aligned}
   Z_c&=\sum_s\mathrm{e}^{-\beta E_s}=\sum_E\Omega(E)\mathrm{e}^{-\beta E}=2\mathrm{e}^{-N\beta\varepsilon_1}+2^N\mathrm{e}^{-N\beta\varepsilon_2}\\
   &\overset{N\to\infty}{=}\begin{cases}
   2\mathrm{e}^{-N\beta\varepsilon_1} & \text{if }\mathrm{e}^{-\beta\varepsilon_1}>2\mathrm{e}^{-\beta\varepsilon_2}\\
   2^N\mathrm{e}^{-N\beta\varepsilon_2} & \text{if }\mathrm{e}^{-\beta\varepsilon_1}<2\mathrm{e}^{-\beta\varepsilon_2}
   \end{cases}
   \end{aligned}
   $$

   3. 

   $$
   \begin{aligned}
   F&=-k_BT\ln Z_c=\begin{cases}
   N\varepsilon_1 & \text{if }\varepsilon_1<-k_BT\ln2+\varepsilon_2\\
   N\varepsilon_2-Nk_BT\ln2 & \text{if }\varepsilon_1>-k_BT\ln2+\varepsilon_2
   \end{cases}\\
   U&=-\frac{\partial\ln Z_c}{\partial\beta}=\begin{cases}
   N\varepsilon_1 & \text{if }\varepsilon_1<-k_BT\ln2+\varepsilon_2\\
   N\varepsilon_2 & \text{if }\varepsilon_1>-k_BT\ln2+\varepsilon_2
   \end{cases}
   \end{aligned}
   $$

   4. 内能在 $T_c=(\varepsilon_2-\varepsilon_1)/(k_B\ln2)$ 处突变，因此在 $T=T_c$ 时发生相变。

      $$
      \begin{aligned}
      S&=(U-F)/T=\begin{cases}
      0 & \text{if }T<T_c\\
      Nk_B\ln2 & \text{if }T>T_c
      \end{cases}\\
      L&=T_c\Delta S=Nk_BT_c\ln2=N(\varepsilon_2-\varepsilon_1)
      \end{aligned}
      $$
