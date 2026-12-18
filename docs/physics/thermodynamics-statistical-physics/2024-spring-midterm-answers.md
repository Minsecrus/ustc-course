---
title: "2024 年春季学期热力学与统计物理（A）期中试卷参考解答"
---

# 2024 年春季学期热力学与统计物理（A）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-midterm) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-midterm.pdf)

</div>

1.

   1. 

   $$
   \begin{aligned}
   &Q_1 = W_{12} = R T_1 \ln \frac{V_2}{V_1} \\
   &Q_2 = W_{34} = R T_2 \ln \frac{V_4}{V_3} \\
   &\eta = \frac{W}{Q_1} = \frac{W}{W + Q_2} = 1 - \frac{T_2}{T_1} = \frac{T_1 - T_2}{T_1} \\
   &1 + \frac{Q_2}{W} = \frac{T_1}{T_1 - T_2} \\
   &\frac{Q_2}{W} = \frac{T_2}{T_1 - T_2} \Rightarrow W = \frac{T_1 - T_2}{T_2} Q_2
   \end{aligned}
   $$

   2. 把一摩尔天然气从 $T_o$ 开始到液化需要放出热量为

      $$
      \begin{aligned}
      Q &= \int_{T_l}^{T_o} C_p(\tau)d\tau + L = \int_{T_l}^{T_o} (a + b\tau)d\tau + L \\
        &= a(T_o - T_l) + b(T_o^2 - T_l^2)/2 + L = 6.69 \times 10^3 + 8.19 \times 10^3 \\
        &\simeq 1.49 \times 10^4\ \mathrm{J}
      \end{aligned}
      $$

      做功

      $$
      W = \frac{T_o - T_l}{T_l} \times Q = \frac{300 - 110}{110} \times Q = 2.57 \times 10^4\ \mathrm{J}
      $$

   3. 从 $T_o$ 到 $T_2$ 放出热量

      $$
      \begin{aligned}
      Q_1 &= \int_{T_2}^{T_o} (a + b\tau)d\tau = a(T_o - T_2) + b(T_o^2 - T_2^2)/2 \\
      W_1 &= \frac{T_o - T_2}{T_2} Q_1
      \end{aligned}
      $$

      从 $T_2$ 到液化放出热量

      $$
      \begin{aligned}
      Q_2 &= \int_{T_l}^{T_2} (a + b\tau)d\tau + L = a(T_2 - T_l) + b(T_2^2 - T_l^2)/2 + L \\
          &= Q - Q_1 \\
      W_2 &= \frac{T_o - T_l}{T_l} Q_2
      \end{aligned}
      $$

      节省的功为

      $$
      \begin{aligned}
      \Delta W &= W - (W_1 + W_2) = \frac{T_o - T_l}{T_l}(Q_1 + Q_2) - \frac{T_o - T_2}{T_2} Q_1 - \frac{T_o - T_l}{T_l} Q_2 \\
               &= \frac{T_o - T_l}{T_l} Q_1 - \frac{T_o - T_2}{T_2} Q_1 = \Bigl(\frac{T_o}{T_l} - \frac{T_o}{T_2}\Bigr) Q_1 \\
               &= \Bigl(\frac{300}{110} - \frac{300}{240}\Bigr)\Bigl[18.13(300 - 240) - 8.34 \times 10^{-2} \times (300^2 - 240^2)/2\Bigr] \\
               &= 3.8 \times 10^3\ J
      \end{aligned}
      $$

2.

   1. 假设一开始气体都在左侧，内能为 $U_1$，体积为 $V_1$，完全到右侧后内能为 $U_2$，体积为 $V_2$。整个过程对外做功总量为 $\Delta W = p_2 V_2 - p_1 V_1$，吸热 $\Delta Q = 0$。由热力学第一定律

      $$
      \begin{aligned}
      U_2 - U_1 &= \Delta Q - \Delta W = p_1 V_1 - p_2 V_2 \\
      H_2 = U_2 + p_2 V_2 &= U_1 + p_1 V_1 = H_1
      \end{aligned}
      $$

      因此节流过程是等焓过程。

   2. 

   $$
   \begin{aligned}
   \mu_{\mathrm{JT} } &= \Bigl(\frac{\partial T}{\partial p}\Bigr)_H = \frac{\partial(T, H)}{\partial(p, H)} = \frac{\partial(T, H)}{\partial(T, p)}\frac{\partial(T, p)}{\partial(p, H)} \\
                     &= -\Bigl(\frac{\partial H}{\partial p}\Bigr)_T \Big/ \Bigl(\frac{\partial H}{\partial T}\Bigr)_p \\
   dG &= -SdT + Vdp \qquad H = G + TS \\
   \Bigl(\frac{\partial H}{\partial p}\Bigr)_T &= \Bigl(\frac{\partial G}{\partial p}\Bigr)_T + T\Bigl(\frac{\partial S}{\partial p}\Bigr)_T = V - T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p \\
   \Bigl(\frac{\partial H}{\partial T}\Bigr)_p &= C_p \\
   \mu_{\mathrm{JT} } &= \frac{1}{C_p}\Bigl[T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V\Bigr]
   \end{aligned}
   $$

   3. 理想气体 $V = RT/p$，

      $$
      \begin{aligned}
      T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V &= 0 \\
      \mu_{\mathrm{JT} } &= 0
      \end{aligned}
      $$

   4. 

   $$
   \begin{aligned}
   \Bigl(\frac{\partial V}{\partial T}\Bigr)_p &= \frac{\partial(V, p)}{\partial(T, p)} = \frac{\partial(V, p)}{\partial(V, T)}\frac{\partial(V, T)}{\partial(T, p)} \\
     &= -\Bigl(\frac{\partial p}{\partial T}\Bigr)_V \Big/ \Bigl(\frac{\partial p}{\partial V}\Bigr)_T = -\Bigl[\frac{R}{V} + \frac{c}{V^2}\Bigr] \Big/ \Bigl[-\frac{RT}{V^2} - 2\frac{c(T - T_B)}{V^3}\Bigr] \\
   T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p - V &= \frac{\frac{RT}{V} + \frac{cT}{V^2} }{\frac{RT}{V^2} + \frac{2c(T - T_B)}{V^3} } - V = \frac{c(2T_B - T)}{RT + 2c(T - T_B)/V} \\
   \mu_{\mathrm{JT} } &= \frac{1}{C_p}\frac{c(2T_B - T)}{RT + 2c(T - T_B)/V}
   \end{aligned}
   $$

3.

   1. 

   $$
   \begin{aligned}
   dF &= -SdT + \sigma dA \\
   \Bigl(\frac{\partial S}{\partial A}\Bigr)_T &= -\Bigl(\frac{\partial \sigma}{\partial T}\Bigr)_A = -\sigma' \\
   S(T, A) &= S(T, 0) - \sigma' A
   \end{aligned}
   $$

      当表面积为零时，表面熵为零，因此

      $$
      S(T, A) = -\sigma' A \qquad\qquad s(T) = \frac{S}{A} = -\sigma'
      $$

      $$
      \begin{aligned}
      U(T, A) &= u(T)A = F + TS \\
      u &= \frac{U}{A} = \Bigl(\frac{\partial U}{\partial A}\Bigr)_T = \Bigl(\frac{\partial F}{\partial A}\Bigr)_T + T\Bigl(\frac{\partial S}{\partial A}\Bigr)_T = \sigma - T\sigma' \\
      f &= u - Ts = \sigma
      \end{aligned}
      $$

   2. 在保持温度和体积不变，达到平衡后体系自由能极小，因此表面积应该极小。形状应该是球面。

   3. 变为底面半径为 $r$ 长度为 $l$ 的圆柱体后，表面积 $A = 2\pi r^2 + 2\pi r l$。总体积 $V = \pi r^2 l$ 保持不变，因此 $l = V/(\pi r^2)$，$A = 2\pi r^2 + 2V/r$，

      $$
      \begin{aligned}
      dF &= -SdT + \mathcal{F}dl + \sigma dA = -SdT - \frac{2V\mathcal{F} }{\pi r^3}dr + \sigma(4\pi r - 2V/r^2)dr \\
         &= -SdT + [\sigma(4\pi r - 2V/r^2) - 2V\mathcal{F}/(\pi r^3)]dr
      \end{aligned}
      $$

      达到平衡后，自由能极小，有

      $$
      \begin{aligned}
      &\sigma(4\pi r - 2V/r^2) - 2V\mathcal{F}/(\pi r^3) = 0 \\
      &\sigma = \frac{2V\mathcal{F} }{\pi r^3}\frac{1}{4\pi r - 2V/r^2} = \frac{2\pi r^2 l \mathcal{F} }{\pi r^3}\frac{1}{4\pi r - 2\pi r^2 l/r^2} \\
      &\phantom{\sigma} = \frac{\mathcal{F}l}{\pi r(2r - l)}
      \end{aligned}
      $$

4.

   1. 由于超流液氦可以通过细管，因此两边的超流液氦必须保持化学势相同。同时正常液体和超流液体也达到平衡，因此两边的正常流体化学势也相同。而化学势是温度 $T$ 和压强 $p$ 的函数，因此两边温度相同时，压强也相同。

   2. 

   $$
   d\mu = -sdT + vdp
   $$

      超流液氦的 $s$ 和 $v$ 均可以当成零，因此平衡时超流液氦的化学势是常数。由此正常液氦的化学势也是常数，

      $$
      \begin{aligned}
      0 &= -sdT + vdp \qquad\qquad \Rightarrow \qquad \frac{dp}{dT} = \frac{s}{v} \\
      \Delta p &= \rho g \Delta h = \int_T^{T+\Delta T} \frac{s}{v}dT \\
      \Delta h &= \int_T^{T+\Delta T} \frac{s}{v\rho g}dT = \int_T^{T+\Delta T} \frac{s}{mg}dT
      \end{aligned}
      $$

   3. 熵

      $$
      \begin{aligned}
      C_p(T) &= C T^a \qquad a = 6.2 \\
      S(T) &= S(0) + \int_0^T \frac{C_p(\tau)}{\tau}d\tau = \int_0^T C\tau^{a-1}d\tau \\
           &= \frac{C}{a} T^a \\
      \Delta h &= \int_1^{1.5} \frac{\frac{C}{a} T^a}{mg}dT \\
               &= \frac{C}{a(a+1)mg}\bigl[T_2^{a+1} - T_1^{a+1}\bigr] \\
               &\simeq 0.02\ \mathrm{m}
      \end{aligned}
      $$

5.

   1. 考虑吸引作用后，$p$ 减小，从 $p$ 的表达式可以得到 $a(T) > 0$。

   2. 

   $$
   \begin{aligned}
   dF &= -SdT - pdV \\
   C_V &= T\Bigl(\frac{\partial S}{\partial T}\Bigr)_V \\
   \Bigl(\frac{\partial C_V}{\partial V}\Bigr)_T &= T\frac{\partial^2 S}{\partial V \partial T} = T\Bigl(\frac{\partial}{\partial T}\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\Bigr)_V \\
     &= T\Bigl(\frac{\partial^2 p}{\partial T^2}\Bigr)_V = -\frac{T a''}{V^2} \\
   C_V(T, V) &= C_V(T, \infty) + \int_\infty^V \Bigl(\frac{\partial C_V(T, v)}{\partial v}\Bigr)_T dv = C_V(T, \infty) - \int_\infty^V \frac{T a''}{v^2}dv \\
     &= C_V^0(T) + \frac{T a''}{V} \\
   dS &= \Bigl(\frac{\partial S}{\partial T}\Bigr)_V dT + \Bigl(\frac{\partial S}{\partial V}\Bigr)_T dV = \frac{C_V}{T}dT + \Bigl(\frac{\partial p}{\partial T}\Bigr)_V dV \\
     &= \Bigl[\frac{C_v^0(T)}{T} + \frac{a''}{V}\Bigr]dT + \Bigl[\frac{R}{V - b} - \frac{a'}{V^2}\Bigr]dV \\
   S(T, V) &= S_0(T_0, V_0) + R\ln\frac{V - b}{V_0 - b} + a'(T_0)\Bigl[\frac{1}{V} - \frac{1}{V_0}\Bigr] \\
     &\quad + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + \frac{a'(T) - a'(T_0)}{V} \\
     &= S_0(T_0, V_0) + R\ln\frac{V - b}{V_0 - b} - \frac{a'(T_0)}{V_0} + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + \frac{a'(T)}{V} \\
     &= S_0(T_0, V_0) + R\ln\frac{V}{V - V_0} - \frac{a'(T_0)}{V_0} + \int_{T_0}^T \frac{C_V^0(\tau)}{\tau}d\tau + R\ln\frac{V - b}{V} + \frac{a'(T)}{V} \\
     &= S_0(T, V) + R\ln\frac{V - b}{V} + \frac{a'(T)}{V} \\
   \Delta S &= R\ln\frac{V - b}{V} + \frac{a'(T)}{V}
   \end{aligned}
   $$

   3. 相互作用导致熵减小，因此 $a'(T) < 0$

   4. 压强增大 $\Rightarrow$ 体积减小，因此压强增大热容变大意味着体积减小时热容变大，因此 $a'' > 0$。
