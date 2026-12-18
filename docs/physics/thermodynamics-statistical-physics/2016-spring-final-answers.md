---
title: "2016 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2016 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2016-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2016-spring-final-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2016-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2016-spring-final.pdf)

</div>

1.

   1. 

   $$
   \begin{aligned}
   z&=\sum_l\omega_l e^{-\beta\varepsilon_l}=1+3e^{-\beta\varepsilon}\\
   U&=-N\frac{\partial\ln z}{\partial\beta}=\frac{3N\varepsilon e^{-\beta\varepsilon} }{1+3e^{-\beta\varepsilon} }\\
   S&=k_B(N\ln z+\beta U)=Nk_B\Bigl[\ln(1+3e^{-\beta\varepsilon})+\frac{3\beta\varepsilon e^{-\beta\varepsilon} }{1+3e^{-\beta\varepsilon} }\Bigr]
   \end{aligned}
   $$

   2. 

   $$
   \begin{aligned}
   C=\frac{\partial U}{\partial T}&=3Nk_B(\beta\varepsilon)^2\Bigl[-\frac{3e^{-2\beta\varepsilon} }{(1+3e^{-\beta\varepsilon})^2}+\frac{e^{-\beta\varepsilon} }{1+3e^{-\beta\varepsilon} }\Bigr]\\
   &=3Nk_B\frac{(\beta\varepsilon)^2e^{-\beta\varepsilon} }{(1+3e^{-\beta\varepsilon})^2}\\
   (\Delta E)^2&=N\frac{\partial^2\ln z}{\partial\beta^2}=Ck_BT^2
   \end{aligned}
   $$

2.

   1. 

   $$
   \begin{aligned}
   z_A&=\int\frac{d^3p\,d^3x}{h^3}e^{-\beta\varepsilon_A(\mathbf{p})}=V\Bigl(\frac{2m_A\pi k_BT}{h^2}\Bigr)^{3/2}e^{-\beta\varepsilon_A}\\
   Z_A&=\frac{z_A^{N_A} }{N_A!}\\
   F_A&=-k_BT\ln Z_A=-k_BT\Bigl[N_A\ln V\Bigl(\frac{2m_A\pi k_BT}{h^2}\Bigr)^{3/2}-\beta\varepsilon_A-N_A\ln N_A+N_A\Bigr]\\
   &=N_A\varepsilon_A-N_Ak_BT\ln\frac{V}{N_A}\Bigl(\frac{2m_A\pi k_BT}{h^2}\Bigr)^{3/2}-N_Ak_BT\\
   p&=-\frac{\partial F}{\partial V}=\frac{N_Ak_BT}{V}\\
   \mu_A&=\frac{\partial F}{\partial N_A}=\varepsilon_A-k_BT\ln\frac{V}{N_A}\Bigl(\frac{2m_A\pi k_BT}{h^2}\Bigr)^{3/2}
   \end{aligned}
   $$

   2. 

   $$
   \begin{aligned}
   Z&=Z_AZ_BZ_C=\frac{z_A^{N_A}z_B^{N_B}z_C^{N_C} }{N_A!N_B!N_C!}\\
   F&=-k_BT\ln Z=F_A+F_B+F_C\\
   p&=\frac{\partial F}{\partial V}=\frac{(N_A+N_B+N_C)k_BT}{V}\\
   \mu_i&=\varepsilon_i-k_BT\ln\frac{V}{N_i}\Bigl(\frac{2\pi m_ik_BT}{h^2}\Bigr)^{3/2}
   \end{aligned}
   $$

   3. 

   $$
   \begin{aligned}
   0&=\mu_A+\mu_B-\mu_C\\
   \frac{\varepsilon_A+\varepsilon_B-\varepsilon_C}{k_BT}&=\ln\frac{N_C}{N_AN_B}+\ln V\Bigl(\frac{2\pi m_Am_Bk_BT}{m_Ch^2}\Bigr)^{3/2}\\
   K&=\frac{1}{V}\Bigl(\frac{h^2m_C}{2\pi m_Am_Bk_BT}\Bigr)^{3/2}e^{\beta(\varepsilon_A+\varepsilon_B-\varepsilon_C)}
   \end{aligned}
   $$

3.

   1. 解法一：

      $$
      \begin{aligned}
      D(\varepsilon)&=2\int\delta(\varepsilon-\varepsilon_0-\mathbf{p}^2/2m-m\omega^2\mathbf{r}^2/2)\frac{d^2r\,d^2p}{h^2}\\
      &=2\frac{\varepsilon-\varepsilon_0}{(\hbar\omega)^2}
      \end{aligned}
      $$

      解法二：二维谐振子势的本征能量为

      $$
      \varepsilon_{n_x,n_y}=\varepsilon_0+(n_x+1/2)\hbar\omega+(n_y+1/2)\hbar\omega=\varepsilon_0+(n_x+n_y+1)\hbar\omega
      $$

      由此，能级为 $\varepsilon_n=\varepsilon_0+(n+1)\hbar\omega$ 时，允许的 $n_x=0,1,\cdots,n$。考虑到每个光子具有两种偏振，因此该能级简并度为

      $$
      \omega_n=2(n+1)=2(\varepsilon-\varepsilon_0)/(\hbar\omega)
      $$

      因此态密度为

      $$
      D(\varepsilon)=\frac{\omega_n}{\hbar\omega}=\frac{(\varepsilon-\varepsilon_0)}{(\hbar\omega)^2}
      $$

   2. 

   $$
   \begin{aligned}
   N&=\int\frac{D(\varepsilon)}{e^{\beta(\varepsilon-\mu)}-1}d\varepsilon=\frac{2}{(\hbar\omega)^2}\int_{\varepsilon_0}^{\infty}\frac{\varepsilon-\varepsilon_0}{e^{\beta(\varepsilon-\mu)}-1}d\varepsilon\\
   &=\frac{2}{(\hbar\omega)^2}\int_0^{\infty}\frac{\varepsilon}{e^{\beta(\varepsilon+\varepsilon_0-\mu)}-1}d\varepsilon
   \end{aligned}
   $$

   3. 答：发生 BEC 时，$\mu=\varepsilon_0$

      $$
      \begin{aligned}
      N&=\frac{2}{(\hbar\omega)^2}\int_0^{\infty}\frac{\varepsilon}{e^{\beta\varepsilon}-1}d\varepsilon=2\Bigl(\frac{k_BT}{\hbar\omega}\Bigr)^2\int_0^{\infty}\frac{x}{e^x-1}dx\\
      &=\frac{\pi^2}{3}\Bigl(\frac{k_BT}{\hbar\omega}\Bigr)^2
      \end{aligned}
      $$

      $$
      T_C=\frac{\sqrt{3N}\hbar\omega}{\pi k_B}
      $$

   4. 答：BEC 后系统的化学势始终为 $\varepsilon_0$。因此激发态上的粒子数为 $N_{\mathrm{ex} }=(\pi^2/3)\bigl(\frac{k_BT}{\hbar\omega}\bigr)^2$。因此 $N_0=N-N_{\mathrm{ex} }=N[1-(T/T_C)^2]$。

4.

   1. 

   $$
   \begin{gathered}
   a_i=\frac{\omega_i}{e^{\beta(\varepsilon_i-\mu)}+1}\\
   a_c=\frac{2}{e^{\beta(\varepsilon_c-\mu)}+1}\\
   a_v=\frac{2}{e^{\beta(\varepsilon_v-\mu)}+1}
   \end{gathered}
   $$

   2. 

   $$
   \begin{gathered}
   a_v=2\\
   a_c=0
   \end{gathered}
   $$

   3. 

   $$
   \begin{aligned}
   2&=a_c+a_v\\
   2&=\frac{2}{e^{\beta(\varepsilon_c-\mu)}+1}+\frac{2}{e^{\beta(\varepsilon_v-\mu)}+1}\\
   &=2\frac{e^{\beta(\varepsilon_v-\mu)}+e^{\beta(\varepsilon_c-\mu)}+2}{e^{\beta(\varepsilon_v+\varepsilon_c-2\mu)}+e^{\beta(\varepsilon_v-\mu)}+e^{\beta(\varepsilon_c-\mu)}+1}\\
   1&=e^{\beta(\varepsilon_v+\varepsilon_c-2\mu)}\\
   \mu&=\frac{\varepsilon_c+\varepsilon_v}{2}\\
   a_c&=\frac{2}{e^{\beta(\varepsilon_c-\mu)}+1}=\frac{2}{e^{\beta(\varepsilon_c-\varepsilon_v)/2}+1}\\
   a_v&=\frac{2}{e^{\beta(\varepsilon_v-\mu)}+1}=\frac{2}{e^{-\beta(\varepsilon_c-\varepsilon_v)/2}+1}\\
   &=2-a_c\\
   U&=a_v\varepsilon_v+a_c\varepsilon_c=2\varepsilon_v+\frac{2(\varepsilon_c-\varepsilon_v)}{e^{\beta(\varepsilon_c-\varepsilon_v)/2}+1}\\
   C&=\frac{\partial U}{\partial T}=k_B\Bigl(\frac{\varepsilon_c-\varepsilon_v}{k_BT}\Bigr)^2\frac{e^{\beta(\varepsilon_c-\varepsilon_v)/2} }{[e^{\beta(\varepsilon_c-\varepsilon_v)/2}+1]^2}
   \end{aligned}
   $$

5.

   1. 答：系统有三个磁矩，每个磁矩可能取值为 $\pm1$。因此体系共有 8 个可能的态。

      $$
      \begin{aligned}
      &E(+++)=3J+3H\\
      &E(-++)=E(+-+)=E(++-)=-J+H\\
      &E(--+)=E(-+-)=E(+--)=-J-H\\
      &E(---)=3J-3H\\
      &\begin{aligned}
      Z&=\sum_{\{\sigma_i=\pm1\} }e^{-\beta\mathcal{H} }=e^{-\beta(3J+3H)}+e^{-\beta(3J-3H)}+3e^{-\beta(-J+H)}+3e^{-\beta(-J-H)}\\
      &=2e^{-3\beta J}\cosh(3\beta H)+6e^{\beta J}\cosh(\beta H)\\
      U&=-\frac{\partial\ln Z}{\partial\beta}=\frac{6}{Z}\begin{bmatrix}Je^{-3\beta J}\cosh(3\beta H)-He^{-3\beta J}\sinh(3\beta H)\\-Je^{\beta J}\cosh(\beta H)+He^{\beta J}\sinh(\beta H)\end{bmatrix}\\
      M&=\frac{-1}{\beta}\Bigl(\frac{\partial\ln Z}{\partial H}\Bigr)_\beta\\
      &=\frac{2}{Z}\Bigl[e^{-3\beta J}\sinh(3\beta H)+3e^{\beta J}\sinh(\beta H)\Bigr]
      \end{aligned}
      \end{aligned}
      $$

   2. 解法一：温度为零时，体系处于能量最低的能级上。外磁场为零时，有六个态的能量为 $-J$，利用 Boltzmann 关系，

      $$
      S=k_B\ln 6
      $$

      解法二：利用 $S=k_B(\ln Z+\beta U)$，得到相同结果。

6.

   1. 

   $$
   z=\sum_l(2l+1)e^{-l(l+1)\Theta_r/T}
   $$

   2. 答：角动量为 $l$ 的分子数为

      $$
      a_l=\frac{N}{z}(2l+1)e^{-l(l+1)\Theta_r/T}
      $$

      频率为 $\nu_-(l)$ 的出射光是是受到角动量为 $l$ 的分子的散射，频率为 $\nu_+(l)$ 的出射光是是受到角动量为 $l+2$ 的分子的散射，因此两个频率出射光的强度比例为

      $$
      \frac{I[\nu_-(l)]}{I[\nu_+(l)]}=\frac{a_l}{a_{l+2} }=\frac{(2l+1)e^{-l(l+1)\Theta_r/T} }{(2l+5)e^{-(l+2)(l+3)\Theta_r/T} }=\frac{2l+1}{2l+5}e^{(4l+6)\Theta_r/T}
      $$

   3. 答：分子数最多的角动量 $l_{\max}$ 满足

      $$
      \begin{aligned}
      0&=\frac{\partial a_l}{\partial l}=\frac{N}{z}\Bigl[2e^{-l(l+1)\Theta_r/T}-(2l+1)^2(\Theta_r/T)e^{-l(l+1)\Theta_r/T}\Bigr]\\
      l_{\max}&=\sqrt{\frac{T}{2\Theta_r} }-\frac12=6.86\simeq 7
      \end{aligned}
      $$

      由此，光强最大的出射光和入射光频率差为 $\Delta\nu=-(4l_{\max}+6)k_B\Theta_r/h$ 或者 $\Delta\nu=(4l_{\max}-2)k_B\Theta_r/h$。
