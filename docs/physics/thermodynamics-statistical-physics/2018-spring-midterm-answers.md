---
title: "2018 年春季学期热力学与统计物理（A）期中试卷参考解答"
---

# 2018 年春季学期热力学与统计物理（A）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2018-spring-midterm) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2018-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-midterm.pdf)

</div>

- **一、** 

  $$
  \begin{aligned}
  &pV_L = NRT_L \to V_L = NRT_L/p \qquad pV_R = NRT_R \to V_R = NRT_R/p\\
  &2V = V_L+V_R = NR(T_L+T_R)/p\\
  &p = NR(T_L+T_R)/(2V)\\
  &\rho_L = N/V_L = p/RT_L = \frac{N(T_L+T_R)}{2VT_L} \qquad \rho_R = \frac{N(T_L+T_R)}{2VT_R}\\
  &\dot S_e = \frac{-\dot Q_L}{T_L}+\frac{\dot Q_R}{T_R} = \kappa\Bigl(-\frac{T_L-T_R}{T_L}+\frac{T_L-T_R}{T_R}\Bigr)\\
  &\phantom{\dot S_e} = \kappa\Bigl(\frac{T_L}{T_R}+\frac{T_R}{T_L}-2\Bigr)
  \end{aligned}
  $$

- **二、** 1.

  $$
  \begin{aligned}
  S(T,V) &= S(0,V)+\int_0^T\Bigl(\frac{\partial S}{\partial T}\Bigr)_V d\tau\\
  &= 0+\int_0^T\frac{C_v(\tau,V)}{\tau}d\tau\\
  &= \int_0^T\frac{C(\Theta_D/\tau)}{\tau}d\tau
  \end{aligned}
  $$

  2.

  $$
  \begin{aligned}
  \Bigl(\frac{\partial p}{\partial T}\Bigr)_V = \Bigl(\frac{\partial S}{\partial V}\Bigr)_T &= \Bigl(\frac{\partial}{\partial V}\Bigr)_T\int_0^T\frac{C(\Theta_D/\tau)}{\tau}d\tau\\
  &= \int_0^T\frac{C'(\Theta_D/\tau)}{\tau^2}\frac{d\Theta_D}{dV}d\tau\\
  &= -\frac{1}{\Theta_D}\frac{d\Theta_D}{dV}\int_0^T C'(\Theta_D/\tau)d(\Theta_D/\tau)\\
  &= -\frac{1}{\Theta_D}\frac{d\Theta_D}{dV}C(\Theta_D/T)\\
  &= -\frac{d\ln\Theta_D}{dV}C_V(T,V)
  \end{aligned}
  $$

  3.

  $$
  \begin{aligned}
  \alpha = \frac{1}{V}\Bigl(\frac{\partial V}{\partial T}\Bigr)_p &= \frac{1}{V}\frac{\partial(V,p)}{\partial(T,p)} = \frac{1}{V}\frac{\partial(V,p)}{\partial(V,T)}\frac{\partial(V,T)}{\partial(T,p)}\\
  &= -\frac{1}{V}\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\Bigl(\frac{\partial V}{\partial p}\Bigr)_T = \kappa_T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\\
  &= -\frac{d\ln\Theta_D}{dV}\kappa_T C_V(T,V)
  \end{aligned}
  $$

  因为 $d\ln\Theta_D/dV$ 和 $\kappa_T$ 与温度无关，因此 $\alpha$ 对温度的依赖关系和热容相同。即在高温时为常数，低温时和 $T^3$ 成正比。

- **三、** 1.

  $$
  \begin{aligned}
  s_l &= s_l(0,v_l)+\int_0^R\Bigl(\frac{\partial s}{\partial T}\Bigr)_V dT = 0+\int_0^R\frac{c_V}{T}dT\\
  &= RT/T_0
  \end{aligned}
  $$

  2. 从稳定性条件，压强增大时体积减小。所以固体相更加稳定。

  3.

  $$
  \frac{dp}{dT}=\frac{s_s-s_l}{v_s-v_l}
  $$

  由于 $v_s-v_l<0$，低温下 $T<T_0\ln 2\simeq 200$~mK 时，固态摩尔熵大于液态摩尔熵，因此共存线斜率小于零；高温 $T>T_0\ln 2\simeq 200$~mK 时，液态摩尔熵大于固态摩尔熵，共存线斜率大于零。又因为，高压下固态更稳定，因此相图如图。

  <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2018-spring-midterm-answers-fig-01.svg" alt="图 1" /></div>

- **四、** 

  $$
  \begin{gathered}
  dU = TdS-pdV+Ed\mathcal{P}_d\\
  d\tilde F = -SdT-pdV-\mathcal{P}_d dE\\
  \Bigl(\frac{\partial\mathcal{P}_d}{\partial V}\Bigr)_{N,T,E} = \Bigl(\frac{\partial p}{\partial E}\Bigr)_{N,T,V} = \sum_{n>1}\partial_E B_n\rho^n = \sum_{n>1}\frac{N^n\partial_E B_n}{V^n}\\
  \int_\infty^V\Bigl(\frac{\partial\mathcal{P}_d}{\partial V}\Bigr)_{N,T,E}dV = \int_\infty^V\Bigl[\sum_{n>1}\frac{N^n\partial_E B_n}{V^n}\Bigr]dV\\
  \mathcal{P}_d-\mathcal{P}_{d0} = -\sum_{n>1}\frac{N^n(\partial_E B_n)}{(n-1)V^{n-1} }\\
  \mathcal{P}_d = NP_{d0}-V\sum_{n>1}\frac{(\partial_E B_n)}{n-1}\rho^n\\
  P_d(T,E,\rho) = \frac{\mathcal{P}_d}{V} = P_{d0}\rho-\sum_{n>1}\frac{(\partial_E B_n)}{n-1}\rho^n
  \end{gathered}
  $$

  $$
  \begin{aligned}
  \Bigl(\frac{\partial p}{\partial V}\Bigr)_{N,T,E} &= -\frac{NRT}{V^2}-\sum_{n>1}\frac{nN^nB_n}{V^{n+1} } = -\frac{1}{V}\Bigl[RT\rho+\sum_{n>1}nB_n\rho^n\Bigr]\\
  \frac{1}{V}\Bigl(\frac{\partial V}{\partial E}\Bigr)_{N,T,p} &= \frac{1}{V}\frac{\partial(V,p)}{\partial(E,p)} = \frac{1}{V}\frac{\partial(V,E)}{\partial(E,p)}\frac{\partial(V,p)}{\partial(V,E)}\\
  &= -\frac{1}{V}\Bigl(\frac{\partial p}{\partial E}\Bigr)_{T,V}\Bigl(\frac{\partial V}{\partial p}\Bigr)_{T,E} = \frac{-1}{V}\Bigl(\frac{\partial p}{\partial E}\Bigr)_{T,V}\Big/\Bigl(\frac{\partial p}{\partial V}\Bigr)_{T,E}\\
  &= \frac{\sum_{n>1}(\partial_E B_n)\rho^n}{RT\rho+\sum_{n>1}nB_n\rho^n}
  \end{aligned}
  $$

- **五、** 

  $$
  \begin{aligned}
  &U = Mc^2\to M = U/c^2\\
  &r = 2GM/c^2 = 2GU/c^4\\
  &A = 4\pi r^2 = 4\pi(2GU/c^4)^2 = \frac{16\pi G^2U^2}{c^4}\\
  &S = k_BAc^3/(4G\hbar) = \frac{k_Bc^3}{4G\hbar}\frac{16\pi G^2U^2}{c^4}\\
  &\phantom{S} = \frac{4\pi k_BG}{\hbar c}U^2\\
  &\frac{1}{T} = \Bigl(\frac{\partial S}{\partial U}\Bigr)_{J,Q} = \frac{8\pi k_BG}{\hbar c}U = \frac{8\pi k_BG}{\hbar c^3}M
  \end{aligned}
  $$

  辐射功率

  $$
  \begin{aligned}
  P = A\sigma T^4 &= \sigma 4\pi\Bigl(\frac{2GM}{c^2}\Bigr)^2\Bigl(\frac{\hbar c^3}{8\pi GMk_B}\Bigr)^4\\
  &= \frac{\pi^2k_B^4}{60\hbar^3c^2}\frac{16\pi G^2M^2}{c^4}\frac{\hbar^4c^{12} }{8^4\pi^2G^4k_B^4M^4}\\
  &= \frac{\hbar c^6}{15360\pi G^2M^2}\\
  -\frac{d(Mc^2)}{dt} &= P = \frac{\hbar c^6}{15360\pi G^2M^2}\\
  \frac{dM}{dt} &= -\frac{\hbar c^4}{15360\pi G^2M^2} = -\frac{K_{ev} }{M^2}\\
  \int_{M_0}^0 M^2dM &= -\int_0^{\tau_{ev} }K_{ev}dt\\
  \tau_{ev} &= \frac{M_0^3}{3K_{ev} } = \frac{5120\pi G^2}{\hbar c^4}M_0^3
  \end{aligned}
  $$
