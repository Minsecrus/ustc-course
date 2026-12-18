---
title: "2024 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2024 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-final.pdf)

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

1.

   1. 态密度

      $$
      \begin{aligned}
      g(\varepsilon)&=\int\delta(\varepsilon-cp)\frac{d^3pd^3r}{h^3}=\frac{4\pi V}{h^3}\int_0^{\infty}\delta(\varepsilon-cp)p^2dp\\
      &=\frac{4\pi V}{h^3}\frac{p^2}{c}\Big|_{p=\varepsilon/c}=\frac{4\pi V\varepsilon^2}{h^3c^3}
      \end{aligned}
      $$

   2. 

   $$
   \begin{aligned}
   z&=\int_0^{\infty}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=\frac{4\pi V}{h^3c^3}\int_0^{\infty}\varepsilon^2e^{-\beta\varepsilon}d\varepsilon\\
   &=\frac{4\pi V(k_BT)^3}{h^3c^3}\int_0^{\infty}x^2e^{-x}dx=\frac{8\pi V(k_BT)^3}{h^3c^3}\\
   U&=Nk_BT^2\frac{\partial\ln z}{\partial T}=3Nk_BT\\
   S&=Nk_B\ln z+U/T=3Nk_BT+Nk_B\ln\Bigl[\frac{8\pi V(k_BT)^3}{h^3c^3}\Bigr]
   \end{aligned}
   $$

   3. 热容

      $$
      C_v=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{NV}=3Nk_B
      $$

      压强

      $$
      \begin{aligned}
      p&=Nk_BT\frac{\partial\ln z}{\partial V}=\frac{Nk_BT}{V}\\
      H&=U+pV=4Nk_BT\\
      C_p&=\Bigl(\frac{\partial H}{\partial T}\Bigr)_{N,p}=4Nk_B
      \end{aligned}
      $$

2.

   1. 系统配分函数为

      $$
      Z=\prod_{i=1}^{N}\Bigl[1+e^{-\beta\varepsilon_i}\Bigr]
      $$

   2. 

   $$
   \begin{aligned}
   U&=-\frac{\partial\ln Z}{\partial\beta}=\sum_{i=1}^{N}\frac{\varepsilon_ie^{-\beta\varepsilon_i} }{e^{-\beta\varepsilon_i}+1}=\sum_{i=1}^{N}\frac{\varepsilon_i}{e^{\beta\varepsilon_i}+1}=\frac{N\varepsilon}{e^{\beta\varepsilon}+1}\\
   S&=k_B[\ln Z+U/T]=k_B\sum_i\Bigl[\ln\Bigl(1+e^{-\beta\varepsilon_i}\Bigr)+\frac{\beta\varepsilon_i}{e^{\beta\varepsilon_i}+1}\Bigr]
   \end{aligned}
   $$

   3. 热容

      $$
      \begin{aligned}
      C=\frac{\partial U}{\partial T}&=\sum_i\frac{\varepsilon_i^2}{k_BT^2}\frac{e^{\beta\varepsilon_i} }{\bigl[e^{\beta\varepsilon_i}+1\bigr]^2}\\
      &=\frac{N\varepsilon^2}{k_BT^2}\frac{e^{\beta\varepsilon} }{\bigl[e^{\beta\varepsilon}+1\bigr]^2}\\
      &=\begin{cases}
      \dfrac{N\varepsilon^2}{k_BT^2} & k_BT\gg\varepsilon\\[2ex]
      \dfrac{N\varepsilon^2}{k_BT^2}e^{-\varepsilon/(k_BT)} & k_BT\ll\varepsilon
      \end{cases}
      \end{aligned}
      $$

   4. 无序时

      $$
      \begin{aligned}
      C&=\sum_{i=1}^{N}\frac{1}{\varepsilon_M}\int_0^{\varepsilon_M}d\varepsilon_i\frac{\varepsilon_i^2}{k_BT^2}\frac{e^{\beta\varepsilon_i} }{[e^{\beta\varepsilon_i}+1]^2}=\frac{Nk_B^2T}{\varepsilon_M}\int_0^{\varepsilon_M/(k_BT)}\frac{x^2e^x}{(e^x+1)^2}dx\\
      &\simeq\frac{Nk_B^2T}{\varepsilon_M}\int_0^{\infty}\frac{x^2e^x}{(e^x+1)^2}dx=\frac{N\pi^2k_B^2T}{6\varepsilon_M}
      \end{aligned}
      $$

3.

   1. 

   $$
   \begin{aligned}
   N&=\int\frac{d^2pd^2r}{h^2}=\frac{\pi A}{h^2}p_F^2\\
   \varepsilon_F&=\frac{p_F^2}{2m}=\frac{h^2}{2\pi mA}N\\
   U&=\int\varepsilon_p\frac{d^2pd^2r}{h^2}=\frac{A\pi}{mh^2}\int_0^{p_F}p^3dp=\frac{A\pi}{4mh^2}p_F^4\\
   &=\frac{A\pi}{4h^2}\frac{h^4N^2}{\pi^2A^2}=\frac{h^2N^2}{4m\pi^2A}
   \end{aligned}
   $$

   2. $N\le\Omega_L$ 时，所有电子都处在 $n=0$ 的 Landau 能级上。

      $$
      \begin{aligned}
      U(N,B)&=N\hbar\omega_c/2=\frac{NheB}{4\pi m}\\
      \Delta U(N,B)&=\frac{NheB}{4\pi m}-\frac{h^2N^2}{4m\pi^2A}
      \end{aligned}
      $$

   3. 当电子正好占满第 $\nu$ 个 Landau 能级时，$N=(\nu+1)\Omega_L$，系统能量为

      $$
      \begin{aligned}
      U(N,B)&=\sum_{i=0}^{\nu}(i+1/2)\hbar\omega_c\Omega_L=\Bigl[\frac{\nu(\nu+1)}{2}+\frac{\nu+1}{2}\Bigr]\frac{heB}{2m\pi}\frac{ABe}{h}\\
      &=\frac{(\nu+1)^2}{2}\Omega_L\hbar\omega_c=\frac{N^2}{2}\frac{\hbar\omega_c}{\Omega_L}=\frac{N^2}{2}\frac{\hbar eB/m}{ABe/h}=\frac{\hbar^2N^2}{4\pi mA}=U_0(N)\\
      \Delta U(N,B)&=U(N,B)-U_0(N)=0
      \end{aligned}
      $$

   4. $N=(\nu+1)\Omega_L+\Delta N$，$0\le\Delta N\le\Omega_L$

      $$
      \begin{aligned}
      \Delta U&=\Delta N(\nu+3/2)\hbar\omega_c-\{U_0(N)-U_0[(\nu+1)\Omega_L]\}\\
      &=\Delta N(\nu+3/2)\hbar\omega_c-\frac{h^2}{4\pi^2mA}\Bigl[N^2-(\nu+1)^2\Omega_L^2]\\
      &=\Delta N(\nu+3/2)\hbar\omega_c-\frac{h^2}{4\pi^2mA}[\Delta N^2+2\Delta N(\nu+1)\Omega_L]\\
      &=\Delta N\Bigl[(\nu+3/2)\frac{heB}{2\pi m}-2\frac{h^2}{4\pi^2mA}(\nu+1)\frac{ABe}{h}\Bigr]-\frac{h^2\Delta N^2}{4\pi^2mA}\\
      &=\frac{\Delta NheB}{4\pi m}-\frac{h^2\Delta N^2}{4\pi^2mA}
      \end{aligned}
      $$

      因此 $\Delta U$ 只和 $\Delta N$ 有关，即 $\Delta U$ 是 $N$ 的周期函数。

4.

   1. 单粒子配分函数

      $$
      \begin{aligned}
      z&=\int e^{-\beta\varepsilon_p}\frac{d^3pd^3h}{h^3}=\frac{4\pi V}{h^3}\int_0^{\infty}p^2e^{-p^2/(2mk_BT)}dp\\
      &=\frac{4\pi V(2mk_BT)^{3/2} }{h^3}\int_0^{\infty}x^2e^{-x^2}dx=V\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}
      \end{aligned}
      $$

   2. 速度分布函数

      $$
      \begin{aligned}
      f(\mathbf{p})&=\frac{N}{V}(2\pi mk_BT)^{-3/2}e^{-p^2/(2mk_BT)}\\
      f(\mathbf{v})&=m^3f(\mathbf{p})=\frac{N}{V}\Bigl(\frac{m}{2\pi k_BT}\Bigr)^{3/2}e^{-mv^2/(2k_BT)}
      \end{aligned}
      $$

   3. 频率展宽

      $$
      \begin{aligned}
      \Delta\omega^2&=\frac{\int[\omega(v_x)-\omega_0]^2f(\mathbf{v})d^3vd^3r}{\int f(\mathbf{v})d^3vd^3r}\\
      &=\Bigl(\frac{\omega_0}{c}\Bigr)^2\frac{\int_{-\infty}^{\infty}v_x^2e^{-mv_x^2/(2k_BT)}dv_x}{\int_{-\infty}^{\infty}e^{-mv_x^2/(2k_BT)}dv_x}\\
      &=\frac{2k_BT}{m}\Bigl(\frac{\omega_0}{c}\Bigr)^2\frac{\int_0^{\infty}x^2e^{-x^2}dx}{\int_0^{\infty}e^{-x^2}dx}=\frac{k_BT}{m}\Bigl(\frac{\omega_0}{c}\Bigr)^2
      \end{aligned}
      $$

5.

   1. 巨配分函数

      $$
      \begin{aligned}
      \Xi&=\prod_{i=1}^{N}\Bigl[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]\prod_{\mathbf{pr} }\Bigl[1+e^{-\beta(\varepsilon_p-\mu)}+e^{-2\beta(\varepsilon_p-\mu)}+\cdots\Bigr]\\
      &=\Bigl[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]^N\prod_{\mathbf{pr} }\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]^{-1}\\
      \ln\Xi&=N\ln[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]-\int\frac{d^3pd^3r}{h^3}\ln\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]\\
      &=N\ln[1+e^{\beta(\varepsilon+\mu)}\Bigr]-\frac{4\pi V}{h^3}\int_0^{\infty}\ln\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]p^2dp\\
      &=N\ln[1+e^{\beta(\varepsilon+\mu)}\Bigr]-2\pi V\Bigl(\frac{2mk_BT}{h^2}\Bigr)^{3/2}\int_0^{\infty}\ln\Bigl[1-e^{-x+\beta\mu}\Bigr]x^{1/2}dx
      \end{aligned}
      $$

   2. 处在格点中的粒子数 $n_L$

      $$
      \begin{aligned}
      N_L&=-\frac{\partial\ln\Xi}{\partial(-\beta\varepsilon)}=N\frac{e^{\beta(\varepsilon+\mu)} }{e^{\beta(\varepsilon+\mu)}+1}\\
      &=\frac{N}{e^{-\beta(\varepsilon+\mu)}+1}
      \end{aligned}
      $$

   3. 动量为 $\mathbf{p}$ 的粒子数为

      $$
      n_{\mathbf{p} }=-\frac{\partial\ln\Xi}{\partial(\beta\varepsilon_{\mathbf{p} })}=\frac{1}{e^{\beta(\varepsilon_p-\mu)}-1}
      $$

      发生玻色－爱因斯坦时，$\mu=0$，粒子数最小值为

      $$
      \begin{aligned}
      N_t=N_L+N_F&=\frac{N}{e^{-\beta\varepsilon}+1}+\int\frac{d^3pd^3r}{h^3}\frac{1}{e^{\beta\varepsilon_p}-1}\\
      &=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{4\pi V}{h^3}\int_0^{\infty}\frac{p^2}{e^{p^2/(2mk_BT)}-1}dp\\
      &=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{4\pi V(2mk_BT)^{3/2} }{h^3}\int_0^{\infty}\frac{x^2}{e^{x^2}-1}dx\\
      &=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{2\pi V(2mk_BT)^{3/2} }{h^3}\int_0^{\infty}\frac{t^{1/2} }{e^t-1}dt\\
      &=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{2\pi V(2mk_BT)^{3/2} }{h^3}\Gamma(\tfrac{3}{2})\xi(\tfrac{3}{2})\\
      &=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{V(2\pi mk_BT)^{3/2} }{h^3}\xi(\tfrac{3}{2})\\
      \rho_t=\frac{N_t}{V}&=\frac{N}{V}\frac{1}{e^{-\beta\varepsilon}+1}+\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}\xi(3/2)
      \end{aligned}
      $$
