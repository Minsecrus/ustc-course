---
title: "2022 年春季学期热力学与统计物理（A）期中试卷参考解答"
---

# 2022 年春季学期热力学与统计物理（A）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2022-spring-midterm) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2022-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2022-spring-midterm.pdf)

</div>

1.

   1. 

   $$
   \begin{aligned}
   pV&=NRT\\
   U&=Nu=Nc_VT=N\frac{5R}{2}T=\frac52NRT=\frac52pV
   \end{aligned}
   $$

      $$
      \begin{aligned}
      \Delta U&=U_f-U_i=N_fu_f-N_iu_i=\frac52(p_fV-p_iV)\\
      &=\Delta Nu_i+p_f\Delta V=\Delta Nu_i+p_f\Delta NRT_i/p_f=\Delta N(u_i+RT_i)=\frac72\Delta NRT_i\\
      \Delta N&=\frac{5(p_fV-p_iV)}{7RT_i}=1.155\times10^{3}\,(\mathrm{mol})\\
      N_i&=p_iV/RT_i=8.13\,(\mathrm{mol})\qquad N_f=N_i+\Delta N=1.163\times10^{3}\,(\mathrm{mol})
      \end{aligned}
      $$

   2. 

   $$
   T_f=p_fV/(N_fR)=419.16\,(\mathrm{K})=146\,(^\circ\mathrm{C})
   $$

      快速加气结束后温度超过 80 $^\circ$C，因此不能采用这种加气方案。

   3. $T_f=80^\circ\mathrm{C}=353.16\,\mathrm{K}$

      $$
      \begin{gathered}
      N_fRT_f=p_fV\qquad N_f=1.381\times10^{3}\,(\mathrm{mol})\\
      \Delta N=N_f-N_i=1.373\times10^{3}\,(\mathrm{mol})
      \end{gathered}
      $$

2.

   1. 

   $$
   \begin{gathered}
   C_V=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_{NV}=5NR/2\\
   U(T,V,N)=U(T)=\int_0^T C_V\tau=N[5RT/2+u_0]
   \end{gathered}
   $$

      $u_0$ 为零温时的摩尔内能，通常取为零。

      $$
      \begin{aligned}
      pV&=N_iRT_i=N_fRT_f\qquad\qquad N_f=N_i(T_f/T_i)\\
      \Delta U&=N_fu_0-N_iu_0+\frac52[N_fRT_f-N_iRT_i]=N_fu_0-N_iu_0+\frac52(pV-pV)\\
      &=N_fu_0-N_iu_0
      \end{aligned}
      $$

      注：$u_0=0$ 时，$\Delta U=0$。按照这种回答也给分。

   2. 

   $$
   \begin{aligned}
   \Delta S&=N_f\Bigl[s_0+\frac{5R}{2}\ln T_f+R\ln\frac{V}{N_f}\Bigr]-N_i\Bigl[s_0+\frac{5R}{2}\ln T_i+R\ln\frac{V}{N_i}\Bigr]\\
   &=(N_f-N_i)s_0+\frac{5RN_f}{2}\ln T_f-\frac{5RN_i}{2}\ln T_i+N_fR\ln\frac{V}{N_f}-N_iR\ln\frac{V}{N_i}
   \end{aligned}
   $$

   3. 气体从暖气中吸热，保持压强不变，

      $$
      \begin{gathered}
      \dbar Q=N(T)c_pdT\\
      \Delta Q=\int_{T_i}^{T_f}\frac{pV}{RT}c_pdT=\frac{pV}{R}c_p\ln\frac{T_f}{T_i}
      \end{gathered}
      $$

   4. 温度升高时，有部分气体漏到屋外，因此导致

      $$
      dS=\frac{dU}{T}+\frac{p}{T}dV-\frac{\mu}{T}dN=\frac{dH}{T}-Vdp-\frac{\mu}{T}dN
      $$

      考虑气体熵改变时，除了吸热之外（$\Delta H$）的贡献，还需要考虑物质的量改变的贡献。因此 $\Delta Q$ 和 $T\Delta S$ 并不相同。$\Delta S=\frac{\Delta Q}{T}-\frac{\mu}{T}\Delta N$。

3.

   1. 

   $$
   \begin{aligned}
   S&=-\Bigl(\frac{\partial G}{\partial T}\Bigr)_H=3NCT^2+Nk_B\ln2\cosh\frac{\mu H}{k_BT}-Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu H}{k_BT^2}\\
   &=3NCT^2+Nk_B\ln2\cosh\frac{\mu H}{k_BT}-\frac{N\mu H}{T}\tanh\frac{\mu H}{k_BT}\\
   C_H&=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_H=6NCT^2-Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu H}{k_BT^2}+\frac{N\mu H}{T}\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\\
   &\quad+N\frac{(\mu H)^2}{k_BT^2}\Bigl[1-\frac{\sinh^2\mu H/k_BT}{\cosh^2\mu H/k_BT}\Bigr]\\
   &=6NCT^2+\frac{Nk_B}{\cosh^2(\mu H/k_BT)}\Bigl(\frac{\mu H}{k_BT}\Bigr)^2
   \end{aligned}
   $$

      $$
      \begin{aligned}
      dG&=-SdT-\mu_0MdH\\
      \mu_0M&=-\Bigl(\frac{\partial G}{\partial H}\Bigr)_T=Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu}{k_BT}=N\mu\tanh\mu H/k_BT\\
      \Bigl(\frac{\partial\mu_0M}{\partial T}\Bigr)_H&=-\frac{N\mu^2H}{k_BT^2}\frac{1}{\cosh^2\mu H/k_BT}\\
      \Bigl(\frac{\partial\mu_0M}{\partial H}\Bigr)_T&=\frac{N\mu^2}{k_BT}\frac{1}{\cosh^2\mu H/k_BT}
      \end{aligned}
      $$

      $$
      \begin{aligned}
      C_M&=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_M=T\frac{\partial(S,M)}{\partial(T,M)}=T\frac{\partial(S,M)}{\partial(T,H)}\frac{\partial(T,H)}{\partial(T,M)}\\
      &=T\Bigl[\Bigl(\frac{\partial S}{\partial T}\Bigr)_H\Bigl(\frac{\partial M}{\partial H}\Bigr)_T-\Bigl(\frac{\partial S}{\partial H}\Bigr)_T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
      &=C_H-T\Bigl(\frac{\partial S}{\partial H}\Bigr)_T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T=C_H-\mu_0T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H^2\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
      &=C_H-T\frac{(N\mu^2H/k_BT^2)^2}{N\mu^2/k_BT}\frac{1}{\cosh^2\mu H/k_BT}\\
      &=C_H-Nk_B\Bigl(\frac{\mu H}{k_BT}\Bigr)^2\frac{1}{\cosh^2\mu H/k_BT}=6NCT^2
      \end{aligned}
      $$

   2. 

   $$
   \begin{aligned}
   S(T,H=0)&=3NCT^2+Nk_B\ln2\\
   S(T,H=\infty)&=3NCT^2\\
   \Delta Q=T\Delta S&=Nk_BT\ln2
   \end{aligned}
   $$

   3. 

   $$
   \begin{aligned}
   S(T_i,H=\infty)&=S(T_f,H=0)\\
   3NCT_i^2&=3NCT_f^2+Nk_BT_f\ln2\\
   0&=\Bigl(\frac{T_f}{T_i}\Bigr)^2+\frac{T_f}{T_i}\frac{k_B}{3CT_i}\ln2-1\\
   \frac{T_f}{T_i}&=-\frac{k_B\ln2}{6CT_i}+\sqrt{\frac{(k_B\ln2)^2}{(6CT_i)^2}+1}\\
   T_f&=-\frac{k_B\ln2}{6C}+\sqrt{\frac{(k_B\ln2)^2}{(6C)^2}+T_i^2}
   \end{aligned}
   $$

4.

   1. 从相图上看，压强为 600 Pa 时，水只能处于固体或者气体相，因此在平均火星大气压下，液态的纯净水不能存在。

   2. $d\mu=-sdT+vdp$，因此温度升高时，$\mu$ 下降。冰、水和蒸汽的摩尔熵依次增加，因此 $\mu$—$T$ 的图大体如下。$\mu_s$ 和 $\mu_l$ 相交点为冰点，$\mu_l$ 和 $\mu_v$ 相交点为沸点。

      <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-midterm-answers-fig-01.svg" alt="图 1" /></div>

      $RT\ln(1-x)<0$，因此溶液的化学势比纯洁水要小。这导致冰点降低，沸点升高。

   3. 火星平均大气压接近水的三相点压强，取 $p=p_t$。

      $$
      \begin{aligned}
      &\mu_s(T_t,p_t)=\mu_l^0(T_t,p_t)=\mu_v(T_t,p_t)\\
      &\mu_s(T_m,p_t)=\mu_l(T_m,p_t,x)=\mu_l^0(T_m,p_t)+RT_m\ln(1-x)\\
      &\mu_s(T_t+\Delta T_m,p_t)=\mu_l^0(T_t+\Delta T_m,p_t)+R(T_t+\Delta T_m)\ln(1-x)\\
      &\mu_s(T_t,p_t)-s_s\Delta T_m=\mu_l^0(T_t,p_t)-s_l\Delta T_m+R\Delta T_m\ln(1-x)+RT_t\ln(1-x)\\
      &[s_l-s_s-R\ln(1-x)]\Delta T_m=RT_t\ln(1-x)\\
      &\Delta T_m=\frac{RT_t\ln(1-x)}{s_l-s_t-R\ln(1-x)}=\frac{RT_t^2\ln(1-x)}{L_m-RT_t\ln(1-x)}\simeq-21\ \mathrm{K}
      \end{aligned}
      $$

      类似的

      $$
      \begin{aligned}
      \Delta T_v&=\frac{RT_t\ln(1-x)}{s_l-s_v-R\ln(1-x)}=\frac{RT_t^2\ln(1-x)}{-L_v-RT_t\ln(1-x)}\\
      &=-\frac{RT_t^2\ln(1-x)}{L_v+RT_t\ln(1-x)}=2\ \mathrm{K}
      \end{aligned}
      $$

      因此水可以以溶液形式存在，冰点约为 $-20^\circ$C，沸点约为 2$^\circ$C。

5.

   1. 

   $$
   \begin{aligned}
   U_R&=u(T)V=F+TS\qquad dF=-SdT-pdV\\
   u&=\Bigl(\frac{\partial U}{\partial V}\Bigr)_T=\Bigl(\frac{\partial F}{\partial V}\Bigr)_T+T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T=-p+T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V=-\frac{u}{3}+\frac{T}{3}\frac{du}{dT}\\
   \frac{du}{dT}&=4T\Rightarrow u(T)=aT^4\\
   U_R(T,V)&=aVT^4
   \end{aligned}
   $$

   2. 辐射的等容热容和熵为

      $$
      \begin{aligned}
      C_V&=\Bigl(\frac{\partial U_R}{\partial T}\Bigr)_V=4aVT^3\\
      dS_R&=\Bigl(\frac{\partial S_R}{\partial T}\Bigr)_VdT+\Bigl(\frac{\partial S_R}{\partial V}\Bigr)_TdV=\frac{C_V}{T}dT+\Bigl(\frac{\partial p}{\partial T}\Bigr)_VdV\\
      &=4aVT^2dT+\frac13\frac{du}{dT}dV=4aVT^2dT+\frac{4aT^3}{3}dV\\
      &=d\Bigl[4aVT^3/3\Bigr]\\
      S_R(T,V)&=4aVT^3/3
      \end{aligned}
      $$

      由此可以得到辐射熵和内能的关系

      $$
      \begin{aligned}
      T&=(U_R/aV)^{1/4}\\
      S_R&=\frac{4aV}{3}T^3=\frac{4aV}{3}\Bigl(\frac{U_R}{aV}\Bigr)^{3/4}=\frac43(aV)^{1/4}U_R^{3/4}
      \end{aligned}
      $$

      黑洞质量为 $M$ 时，辐射内能 $U_R=(M_t-M)c^2$，因此辐射熵为

      $$
      S_R=\frac43(aV)^{1/4}c^{3/2}(M_t-M)^{3/4}
      $$

      黑洞熵为 $S_B=(4\pi Gk_B/\hbar c)M^2$，因此总熵为

      $$
      S_t=S_R+S_B=\frac43(aV)^{1/4}c^{3/2}(M_t-M)^{3/4}+(4\pi Gk_B/\hbar c)M^2
      $$

   3. 孤立系统达到平衡时，系统的总熵达到极值，

      $$
      \begin{aligned}
      0&=\Bigl(\frac{\partial S_t}{\partial M}\Bigr)_{M_tV}=-(aV)^{1/4}c^{3/2}(M_t-M)^{-1/4}+(8\pi Gk_B/\hbar c)M\\
      (M_t-M)^{1/4}M&=\frac{a^{1/4}c^{3/2}\hbar c}{8\pi Gk_B}V^{1/4}\\
      (M_t-M)M^4&=\frac{ac^9\hbar^4}{(8\pi Gk_B)^4}V
      \end{aligned}
      $$

   4. 当系统总熵极大时系统是稳定的，因此

      $$
      \begin{aligned}
      0&\ge\frac{\partial^2S_t}{\partial M^2}=-\frac{(aV)^{1/4}c^{3/2} }{4}(M_t-M)^{-5/4}+(8\pi Gk_B/\hbar c)\\
      &=-\frac14\frac{8\pi Gk_B}{\hbar c}\frac{M}{M_t-M}+\frac{8\pi Gk_B}{\hbar c}\\
      0&\ge-\frac14\frac{M}{M_t-M}+1\Rightarrow\frac{M}{M_t-M}\ge4\Rightarrow M\ge\frac45M_t\\
      V&\le\frac{4^4}{5^5}\frac{(8\pi Gk_B)^4}{a\hbar^4c^9}M_t^5
      \end{aligned}
      $$
