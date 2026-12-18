---
title: "2021 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2021 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2021-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-final.pdf)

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

1.

   1. 解法一：单粒子配分函数

      $$
      \begin{aligned}
      z&=\sum_{l=a,b}\sum_{n=0}^{\infty}e^{-\beta(n+1/2)\hbar\omega_l}=\frac{e^{-\beta\hbar\omega_a/2} }{1-e^{-\beta\hbar\omega_a} }+\frac{e^{-\beta\hbar\omega_b/2} }{1-e^{-\beta\hbar\omega_b} }\\
      &=z_a+z_b
      \end{aligned}
      $$

      系统配分函数 $Z=z^N$。

      解法二：

      $$
      \begin{aligned}
      Z&=\sum_{\{l_in_i\} }e^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i} }=\sum_{\{l_i\} }\prod_i\sum_{n_i=0}^{\infty}e^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i} }\\
      &=\sum_{\{l_i\} }\prod_i\frac{e^{-\beta\hbar\omega_{l_i}/2} }{1+e^{-\beta\hbar\omega_{l_i} } }\\
      &=\sum_{N_a=1}^{N}C_N^{N_a}z_a^{N_a}z_b^{N_b}=(z_a+z_b)^N
      \end{aligned}
      $$

   2. 处于长度为 $l$，量子数为 $n$ 的节的个数为

      $$
      \begin{aligned}
      f_{ln}&=\frac{N}{z}e^{-\beta\hbar(n+1/2)\omega_l}\\
      N_l&=\sum_nf_{ln}=\frac{N}{z}z_l=N\frac{z_l}{z_a+z_b}\\
      L&=\sum_{l=a,b}N_ll=N\frac{z_aa+z_bb}{z_a+z_b}
      \end{aligned}
      $$

      解法二：

      $$
      \begin{aligned}
      \overline{N_a}&=\frac{1}{Z}\sum_{\{l_in_i\} }N_ae^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i} }\\
      &=\frac{1}{Z}\sum_{N_a}N_aC_N^{N_a}z_a^{N_a}z_b^{N_b}=\frac{1}{Z}\sum_{N_a}C_N^{N_a}z_a\frac{\partial z_a^{N_a}z_b^{N_b} }{\partial z_a}=\frac{z_a}{Z}\frac{\partial Z}{\partial z_a}\\
      &=\frac{\partial\ln Z}{\partial\ln z_a}=\frac{N}{Z}z_a=N\frac{z_a}{z_a+z_b}\\
      \overline{L}&=\overline{N_aa+N_bb}=\overline{N_aa+(N-N_a)b}=\overline{N_a}a+(N-\overline{N_a})b=N\frac{z_aa+z_bb}{z_a+z_b}
      \end{aligned}
      $$

      高温下，$\beta\hbar\omega_l\ll1$，

      $$
      \begin{aligned}
      z_l&=\frac{e^{-\beta\hbar\omega_l/2} }{1-e^{-\beta\hbar\omega_l} }\simeq\frac{1}{\beta\hbar\omega_l}=\frac{k_BT}{\hbar\omega_a}\\
      L&=N\frac{\frac{ak_BT}{\hbar\omega_a}+\frac{bk_bT}{\hbar\omega_b} }{\frac{k_BT}{\hbar\omega_a}+\frac{k_BT}{\hbar\omega_b} }=N\frac{a\omega_b+b\omega_a}{\omega_a+\omega_b}
      \end{aligned}
      $$

      低温下，$\beta\hbar\omega_a\gg\beta\hbar\omega_b$，

      $$
      \begin{aligned}
      z_l&=\frac{e^{-\beta\hbar\omega_l/2} }{1-e^{-\beta\hbar\omega_l} }\simeq e^{-\beta\hbar\omega_l/2}\\
      L&\simeq N\frac{ae^{-\beta\hbar\omega_a/2}+be^{-\beta\hbar\omega_b/2} }{ae^{-\beta\hbar\omega_a/2}+be^{-\beta\hbar\omega_b/2} }\simeq Nb
      \end{aligned}
      $$

   3. 涨落

      $$
      \begin{aligned}
      L&=N_aa+N_bb=N_aa+(N-N_a)b=Nb+N_a(a-b)\\
      \overline{L}&=Nb+\overline{N_a}(a-b)\\
      \overline{L}^2&=N^2b^2+2N\overline{N_a}(a-b)b+\overline{N_a}^2(a-b)^2\\
      \overline{L^2}&=\overline{[Nb+N_a(a-b)]^2}=\overline{N^2b^2+2NN_a(a-b)b+N_a^2(a-b)^2}\\
      &=N^2b^2+2N\overline{N_a}(a-b)b+\overline{N_a}^2(a-b)^2\\
      \overline{\Delta L^2}&=\overline{L^2}-\overline{L}^2=(\overline{N_a^2}-\overline{N_a}^2)(a-b)^2=\overline{\Delta N_a^2}(a-b)^2\\
      \overline{N_a^2}&=\frac{1}{Z}\frac{1}{Z}\sum_{N_a}N_a^2C_N^{N_a}z_a^{N_a}z_b^{N_b}=\frac{1}{Z}\Bigl(z_a\frac{\partial}{\partial z_a}\Bigr)^2Z=\frac{1}{Z}\frac{\partial^2Z}{\partial(\ln z_a)^2}\\
      &=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}+\Bigl(\frac{\partial\ln Z}{\partial\ln z_a}\Bigr)^2=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}+\overline{N_a}^2\\
      \overline{\Delta N_a^2}&=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}=z_a\frac{\partial}{\partial z_a}\frac{Nz_a}{z_a+z_b}\\
      &=N\Bigl(\frac{z_a}{z_a+z_b}-\frac{z_a^2}{(z_a+z_b)^2}\Bigr)=N\frac{z_az_b}{(z_a+z_b)^2}\\
      \overline{\Delta L^2}&=N\frac{z_az_b(a-b)^2}{(z_a+z_b)^2}
      \end{aligned}
      $$

2.

   1. 

   $$
   \begin{aligned}
   g(\varepsilon)&=\int\delta(\varepsilon-\frac{p^2}{2m}-\frac{1}{2}m\omega^2r^2)\frac{d^2rd^2p}{h^2}\\
   &=\frac{(2\pi)^2}{h^2}\int_0^{\infty}rdr\int_0^{\infty}\delta(\varepsilon-\frac{p^2}{2m}-\frac{1}{2}m\omega^2r^2)pdp\\
   &=\frac{m(2\pi)^2}{h^2}\int_0^{\infty}\Theta(\varepsilon-\frac{1}{2}m\omega^2r^2)rdr\\
   &=\frac{\varepsilon}{(\hbar\omega)^2}
   \end{aligned}
   $$

   2. 单粒子配分函数

      $$
      \begin{aligned}
      z&=\int_0^{\infty}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=\frac{1}{(\hbar\omega)^2}\int_0^{\infty}\varepsilon e^{-\beta\varepsilon}d\varepsilon=\frac{1}{(\hbar\omega\beta)^2}\int_0^{\infty}xe^{-x}dx\\
      &=\frac{1}{(\beta\hbar\omega)^2}=\Bigl(\frac{k_BT}{\hbar\omega}\Bigr)^2
      \end{aligned}
      $$

      能量小于 $\varepsilon_m$ 的粒子数为

      $$
      \begin{aligned}
      N'&=\frac{N}{z}\int_0^{\varepsilon_m}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=N(\beta\hbar\omega)^2\int_0^{\varepsilon_m}\frac{\varepsilon}{(\hbar\omega)^2}e^{-\beta\varepsilon}d\varepsilon\\
      &=N\int_0^{\beta\varepsilon_m}xe^{-x}dx=N(-1-x)e^{-x}\big|_0^{\beta\varepsilon_m}\\
      &=N[1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m}]
      \end{aligned}
      $$

   3. 剩余粒子能量为

      $$
      \begin{aligned}
      U_r&=\int_0^{\varepsilon_m}\varepsilon\frac{N}{z}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=N(\beta\hbar\omega)^2\int_0^{\varepsilon_m}\frac{\varepsilon^2}{(\hbar\omega)^2}e^{-\beta\varepsilon}d\varepsilon\\
      &=\frac{N}{\beta}\int_0^{-\beta\varepsilon_m}x^2e^{-x}dx=Nk_BT(-x^2-2x-2)e^{-x}\big|_0^{\beta\varepsilon_m}\\
      &=Nk_BT\bigl\{2-[2+2\beta\varepsilon_m+(\beta\varepsilon_m)^2]e^{-\beta\varepsilon_m}\bigr\}
      \end{aligned}
      $$

      粒子数为 $N'$，温度为 $T'$ 时系统能量为

      $$
      \begin{aligned}
      U'&=\int_0^{\infty}\varepsilon\frac{N'}{z'}g(\varepsilon)e^{-\beta'\varepsilon}d\varepsilon=N'(\beta'\hbar\omega)^2\int_0^{\infty}\frac{\varepsilon^2}{(\hbar\omega)^2}e^{-\beta'\varepsilon}d\varepsilon\\
      &=\frac{N'}{\beta'}\int_0^{\infty}x^2e^{-x}dx=2N'k_BT'
      \end{aligned}
      $$

      平衡后 $U_r=U'$，因此

      $$
      \begin{aligned}
      T'&=\frac{U_r}{2N'k_B}=\frac{Nk_BT\bigl\{2-[2+2\beta\varepsilon_m+(\beta\varepsilon_m)^2]e^{-\beta\varepsilon_m}\bigr\} }{2Nk_B[1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m}]}\\
      &=T\frac{1-[1+\beta\varepsilon_m+(\beta\varepsilon_m)^2/2]e^{-\beta\varepsilon_m} }{1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m} }
      \end{aligned}
      $$

3.

   1. 分布为 $\{a_l^i\}$，对应的微观态数 $\Omega(\{a_l^i\})$，

      $$
      \begin{aligned}
      \Omega(\{a_l^i\})&=\prod_l\gamma(a_l^e,\omega_l^e)\gamma(a_l^p,\omega_l^p)=\prod_lC_{\omega_l^e}^{a_l^e}C_{\omega_l^p}^{a_l^p}\\
      &=\prod_l\frac{\omega_l^e!}{a_l^e!(\omega_l^e-a_l^e)!}\frac{\omega_l^p!}{a_l^p!(\omega_l^p-a_l^p)!}\\
      \ln\Omega&=\sum_l\Bigl[\ln\frac{\omega_l^e!}{a_l^e!(\omega_l^e-a_l^e)!}+\ln\frac{\omega_l^p!}{a_l^p!(\omega_l^p-a_l^p)!}\Bigr]\\
      &=\sum_l[\omega_l^e\ln\omega_l^e-a_l^e\ln a_l^e-(\omega_l^e-a_l^e)\ln(\omega_l^e-a_l^e)\\
      &\qquad+\omega_l^p\ln\omega_l^p-a_l^p\ln a_l^p-(\omega_l^p-a_l^p)\ln(\omega_l^p-a_l^p)]
      \end{aligned}
      $$

      约束条件：$E=\sum_l(a_l^e\varepsilon_l^e+a_l^p\varepsilon_l^p)$ 以及 $N=-Q/e=\sum_l(a_l^e-a_l^p)$，  

      最可几分布条件为：$0=\delta\ln\Omega-\beta\delta E-\alpha\delta N$

      $$
      \begin{aligned}
      0&=\sum_l[\delta a_l^e(\ln\frac{\omega_l^e-a_l^e}{a_l^e}-\beta\varepsilon_l^e-\alpha)+\delta a_l^p(\ln\frac{\omega_l^p-a_l^p}{a_l^p}-\beta\varepsilon_l^p+\alpha)]\\
      a_l^e&=\frac{\omega_l^e}{e^{\beta\varepsilon_l^e+\alpha}+1}=\frac{\omega_l^e}{e^{\beta(\varepsilon_l^e-\mu)}+1}\\
      a_l^p&=\frac{\omega_l^e}{e^{\beta\varepsilon_l^e-\alpha}+1}=\frac{\omega_l^p}{e^{\beta(\varepsilon_l^p+\mu)}+1}
      \end{aligned}
      $$

      其中参数 $\beta=1/(k_BT)$，$\alpha=-\beta\mu$ 由两个约束条件确定。

   2. 温度为零时，费米函数要么为一要么为零。因为总电荷数为负，因此电子数一定不为零，所以 $\mu=\mu_e>0$。由此正电子数目 $N_p=0$，$N_e=-Q/e+N_p=N$，

      $$
      \begin{aligned}
      N&=2\int\frac{d^3pd^3r}{h^3}\Theta[\mu_e-\varepsilon(\mathbf{p})]=\frac{8\pi V}{h^3}\int_0^{\infty}\Theta[\mu_e-m_ec^2-p^2/(2m_e)]p^2dp\\
      &=\frac{8\pi V}{3h^3}[2m_e(\mu_e-m_ec^2)]^{3/2}\\
      \mu_e&=m_ec^2+\frac{1}{2m_e}\Bigl(\frac{3h^3N}{8\pi V}\Bigr)^{2/3}=m_ec^2+\varepsilon_F
      \end{aligned}
      $$

   3. 低温下化学势 $\mu\simeq\mu_e$，正电子粒子数为

      $$
      \begin{aligned}
      N_p&=2\int\frac{d^3pd^3r}{h^3}\frac{1}{e^{[\mu_e+\varepsilon(\mathbf{p})]/(k_BT)}+1}\simeq2\int\frac{d^3pd^3r}{h^3}e^{-[\mu_e+\varepsilon(p)]/(k_BT)}\\
      &=\frac{8\pi V}{h^3}\int_0^{\infty}dp\,p^2\exp\Bigl\{-\frac{m_ec^2+\varepsilon_F+m_ec^2+p^2/(2m_e)}{k_BT}\Bigr\}\\
      &=\frac{8\pi V}{h^3}e^{-(2m_ec^2+\varepsilon_F)/(k_BT)}(2m_ek_BT)^{3/2}\int_0^{\infty}x^2e^{-x^2}dx\\
      &=2V\Bigl(\frac{2\pi m_ek_BT}{h^3}\Bigr)^{3/2}e^{-(2m_ec^2+\varepsilon_F)/(k_BT)}
      \end{aligned}
      $$

   4. 日常生活里温度 $k_BT\ll m_ec^2$，正电子密度太小，因此可以不考虑正电子的影响。

4.

   1. 单粒子配分函数

      $$
      \begin{aligned}
      z(\Phi)&=\sum_{l=-\infty}^{\infty}e^{-\beta\varepsilon_l}=\sum_{l=-\infty}^{\infty}e^{-\frac{\beta\hbar^2}{2m^*R^2}(l+\Phi/\Phi_0)^2}\\
      &=\sum_{l=-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}\qquad\qquad\Theta=\hbar^2/(2m^*R^2k_B)
      \end{aligned}
      $$

      容易证明对任意整数 $n$，$z(\Phi+n\Phi_0)=z(\Phi)$，

      $$
      \begin{aligned}
      z(\Phi+n\Phi_0)&=\sum_{l=-\infty}^{\infty}e^{-[l+(\Phi+n\Phi_0)/\Phi_0]^2\Theta/T}=\sum_{l=-\infty}^{\infty}e^{-[(l+n)+\Phi/\Phi_0]^2\Theta/T}\\
      &\xLongrightarrow{l'=l+n}\sum_{l'=-\infty}^{\infty}e^{-(l'+\Phi/\Phi_0)^2\Theta/T}=z(\Phi)
      \end{aligned}
      $$

      即 $z(\Phi)$ 是 $\Phi$ 的周期函数，周期为 $\Phi_0$。

   2. 每个粒子的平均能量

      $$
      u(\Phi)=-\frac{\partial\ln z}{\partial\beta}=k_BT^2\frac{\partial\ln z}{\partial T}=\frac{2k_B\Theta}{z}\sum_{l=-\infty}^{\infty}(l+\Phi/\Phi_0)^2e^{-(l+\Phi/\Phi_0)^2\Theta/T}
      $$

      同上题可以证明 $u(\Phi+n\Phi_0)=u(\Phi)$ 是以 $\Phi_0$ 为周期的函数。

   3. 由于 $z$，$u$ 是 $\Phi$ 的周期函数，$j=2\pi R\partial u/\partial\Phi$ 也是 $\Phi$ 的周期函数．假设 $-\Phi_0/2<\Phi<\Phi_0/2$，在此条件下，本征能量最小的态是 $l=0$。因此低温下，

      $$
      \begin{aligned}
      z&=e^{-(\Phi/\Phi_0)^2\Theta/T}+e^{-(\Phi/\Phi_0+1)^2\Theta/T}+e^{-(\Phi/\Phi_0-1)^2\Theta/T}+\cdots\\
      &\simeq e^{-(\Phi/\Phi_0)^2\Theta/T}\\
      u&=\frac{k_BT^2}{z}\frac{\partial z}{\partial T}\simeq\frac{k_B\Theta}{e^{-(\Phi/\Phi_0)^2\Theta/T} }\Bigl(\frac{\Phi}{\Phi_0}\Bigr)^2e^{-(\Phi/\Phi_0)^2\Theta/T}\\
      &=k_B\Theta\Bigl(\frac{\Phi}{\Phi_0}\Bigr)^2\\
      j&=2\pi R\frac{\partial u}{\partial\Phi}=2\pi R=\frac{4\pi Rk_B\Theta}{\Phi_0^2}\Phi
      \end{aligned}
      $$

      高温下，

      $$
      \begin{aligned}
      z&=\sum_{l=-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}\simeq\int_{-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}dl\\
      &=\sqrt{\frac{T}{\Theta} }\int_{-\infty}^{\infty}e^{-x^2}dx=\frac{1}{2}\sqrt{\frac{T\pi}{\Theta} }\\
      u&=k_BT^2\frac{\partial\ln z}{\partial T}=\frac{k_BT}{2}\\
      j&=2\pi R\frac{\partial u}{\partial\Phi}=0
      \end{aligned}
      $$

5.

   1. 磁振子密度为

      $$
      \begin{aligned}
      n&=\int\frac{1}{e^{\beta\varepsilon(\mathbf{p})}-1}\frac{d^3p}{h^3}=\frac{4\pi}{h^3}\int_0^{\infty}\frac{1}{e^{\beta\alpha p^2}-1}p^2dp\\
      &=\frac{2\pi}{h^3(\alpha\beta)^{3/2} }\int_0^{\infty}\frac{\sqrt{x} }{e^x-1}dx=\frac{2\pi}{h^3(\alpha\beta)^{3/2} }\Gamma(3/2)\zeta(3/2)\\
      &=\zeta(3/2)\Bigl(\frac{\pi k_BT}{\alpha h^2}\Bigr)^{3/2}\\
      M&=M_0-\zeta(3/2)\Bigl(\frac{\pi k_BT}{\alpha h^2}\Bigr)^{3/2}
      \end{aligned}
      $$

   2. 相变温度大约在 $M=0$ 处，即

      $$
      T_c=\frac{\alpha h^2}{\pi k_B}\Bigl(\frac{M_0}{\gamma\zeta(3/2)}\Bigr)^{2/3}
      $$

   3. 二维情况下

      $$
      \begin{aligned}
      n&=\int\frac{1}{e^{\beta\varepsilon(\mathbf{p})}-1}\frac{d^2p}{h^2}=\frac{2\pi}{h^2}\int_0^{\infty}\frac{1}{e^{\beta\alpha p^2}-1}pdp\\
      &=\frac{\pi}{\alpha\beta h^2}\int_0^{\infty}\frac{dx}{e^x-1}=\frac{\pi k_BT}{\alpha h^2}\int_0^{\infty}\frac{dx}{e^x-1}
      \end{aligned}
      $$

      被积函数在 $x\to0$ 时为 $\frac{1}{x}$，因此积分发散．因此只要在温度不为零时，都有 $n\to\infty$，因此得到的 $M<0$，由此在自旋波理论下，二维系统没有长程序。
