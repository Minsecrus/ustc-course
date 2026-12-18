---
title: "2023 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2023 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2023-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（130 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-2.pdf)

</div>

- **一、** Stirling 热机使用回热器（regenerator）临时存放热，其工作循环包括如下四个过程。

  - 等温膨胀：气体和温度为 $T_1$ 的高温热源接触，体积从 $V_1$ 膨胀到 $V_2$；
  - 等容降温：保持体积 $V_2$ 不变，气体向回热器释放热量 $Q_r$ 温度降低到 $T_2$；
  - 等温压缩：气体和温度为 $T_2$ 的低温热源接触，体积从 $V_2$ 压缩到 $V_1$；
  - 等容升温：保持体积 $V$ 不变，从回热器回收热，温度升高到 $T_1$。

  以 N 摩尔理想气体为工作物质，其热容 $C_V$ 是不依赖于温度的常数。

  1. 求每个过程系统对外做功和吸热大小。
  2. 计算理想的 Stirling 热机的效率。
  3. 如果回热器的效率是 $\eta_R$，即每个循环系统从回热器回收热量最大值为 $\eta_RQ_r$，剩余部分需要从高温热源吸热来补充，求这种热机的效率。

  **【解答】** 1. 每个过程做功 $\Delta W$ 和吸热 $\Delta Q$

  - 等温膨胀

    $$
    \Delta Q_1=\Delta W_1=\int_{V_1}^{V_2}pdV=\int\frac{NRT_1}{V}dV=NRT_1\ln\frac{V_2}{V_1}
    $$

  - 等容降温

    $$
    \begin{aligned}
    \Delta W_2&=0\\
    \Delta Q_2&=\int_{T_1}^{T_2}C_VdT=C_V(T_2-T_1)\\
    Q_r&=-\Delta Q_2=C_V(T_1-T_2)
    \end{aligned}
    $$

  - 等温压缩

    $$
    \Delta W_3=\Delta Q_3=\int_{V_2}^{V_1}pdV=\int_{V_2}^{V_1}\frac{NRT_2}{V}=NRT_2\ln\frac{V_1}{V_2}=-NRT_2\ln\frac{V_2}{V_1}
    $$

  - 等容升温

    $$
    \begin{aligned}
    \Delta W_4&=0\\
    \Delta Q_4&=\int_{T_2}^{T_1}C_VdT=C_V(T_1-T_2)
    \end{aligned}
    $$

  2. 理想 Stirling 热机效率

  $$
  \begin{aligned}
  \Delta Q&=\Delta Q_1=NRT_1\ln\frac{V_2}{V_1}\\
  \Delta W&=\Delta W_1+\Delta W_2+\Delta W_3+\Delta W_4=NR(T_1-T_2)\ln\frac{V_2}{V_1}\\
  \eta&=\frac{\Delta W}{\Delta Q}=\frac{T_1-T_2}{T_1}=1-\frac{T_2}{T_1}
  \end{aligned}
  $$

  3. 回热器效率为 $\eta_R$，则

  $$
  \begin{aligned}
  \Delta Q&=\Delta Q_1+Q_r-\eta_RQ_r=NRT_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)\\
  \Delta W&=NR(T_1-T_2)\ln\frac{V_2}{V_1}\\
  \eta&=\frac{\Delta W}{\Delta Q}=\frac{(T_1-T_2)\ln\frac{V_2}{V_1} }{T_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)}
  \end{aligned}
  $$

  注（助教评分稿的更正）：上式分子、分母中均应补上因子 $NR$，即

  $$
  \eta=\frac{NR(T_1-T_2)\ln\frac{V_2}{V_1} }{NRT_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)}.
  $$

- **二、** 在面积为 A、距离为 $a$ 的平行金属板之间有温度为 $T$ 的热辐射，金属板的尺寸远大于二者的距离（$\sqrt{A}\gg a$）。在考虑 Casimir 效应（即零点振动的影响）后，辐射对于金属板的压强 $p_1$ 和对侧面的压强 $p_2$ 不同。热辐射的内能密度 $u=U/(Aa)$ 以及压强在经典极限（$k_BT\gg 2\pi\hbar c/a$）下的表达式为

  $$
  u=\frac{\pi^2(k_BT)^4}{15(\hbar c)^3},\qquad p_1=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3},\qquad p_2=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\text{；}
  $$

  在量子极限下（$k_BT\ll 2\pi\hbar c/a$）相应的表达式为

  $$
  u=\frac{\zeta_3(k_BT)^3}{\pi(\hbar c)^2a}-\frac{\pi^2\hbar c}{720a^4},\qquad p_1=-\frac{\pi^2\hbar c}{240a^4},\qquad p_2=\frac{\zeta_3(k_BT)^3}{2\pi(\hbar c)^2a}+\frac{\pi^2\hbar c}{720a^4}\text{。}
  $$

  式中 $k_B$，$\hbar$ 和 $c$ 分别是 Boltzmann，Planck 常数和光速，$\zeta_3=\sum_{n=1}^\infty n^{-3}$。

  1. 证明系统对外做功的元功表达式为 $dW=p_1Ada+p_2adA$。【提示：为简便计算，可以假设金属板为圆形或者正方形。】
  2. 在经典极限下，计算 Gibbs 函数 $G_1(T,p_1,A)=U-TS+p_1Aa$ 和 $G_2(T,a,p_2)=U-TS+p_2Aa$。
  3. 分别求在经典、量子极限下的等容热容 $C_{A,a}(T)$。比较二者的不同之处，猜测导致这种不同的来源。
  4. 求在量子极限下 Casimir 熵 $S=S(U,A,a)$ 的表达式。

  **【解答】** （评分参考：分值分布 3/6/5/6。）

  1. 假设金属板为半径为 $R$ 的圆板，$A=\pi R^2$，作用在金属板上的力为 $F_1=p_1A$、方向垂直于金属板；作用在侧面的力为 $F_2=p_2\times 2\pi Ra$，方向平行于半径方向。当 $a\Rightarrow a+da$，半径 $R\Rightarrow R+dR$ 时，系统对外做功

  $$
  \begin{aligned}
  dW&=F_1da+F_2dR=p_1Ada+2\pi p_2aRdR\\
  &=p_1Ada+p_2ad(\pi R^2)=p_1Ada+p2adA
  \end{aligned}
  $$

  助教评分稿解法（两板各移动 $a/2$；括号内为得分点）：

  <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2023-spring-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

  正方形板：

  $$
  \begin{aligned}
  dW&=(2Ap_1)\Bigl(d\frac a2\Bigr)+(4\sqrt{A}ap_2)\Bigl(d\frac{\sqrt A}{2}\Bigr)\qquad\text{（1 分）}\\
  &=p_1Ada+2\sqrt{A}ap_2\frac{dA}{2\sqrt A}\\
  &=p_1Ada+p_2adA\qquad\text{（2 分）}
  \end{aligned}
  $$

  圆形板：

  $$
  \begin{aligned}
  dW&=(2Ap_1)\Bigl(d\frac a2\Bigr)+\Bigl(2\pi\sqrt{\frac A\pi}\,ap_2\Bigr)d\Bigl(\sqrt{\frac A\pi}\Bigr)\qquad\text{（1 分）}\\
  &=p_1Ada+p_2adA\qquad\text{（2 分）}
  \end{aligned}
  $$

  2.

  $$
  \begin{aligned}
  \Bigl(\frac{\partial S}{\partial T}\Bigr)_{Aa}&=\frac1T\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^2}{15(\hbar c)^3}Aa\\
  \Bigl(\frac{\partial S}{\partial a}\Bigr)_{TA}&=\Bigl(\frac{\partial(p_1A)}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}A-\frac{\zeta_3k_B}{4\pi a^3}A\\
  \Bigl(\frac{\partial S}{\partial A}\Bigr)_{Ta}&=\Bigl(\frac{\partial(p_2a)}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}a+\frac{\zeta_3k_B}{8\pi a^2}\\
  S&=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}Aa+\frac{\zeta_3k_B}{8\pi a^2}A\\
  F&=U-TS=-\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}Aa-\frac{\zeta_3k_BT}{8\pi a^2}A\\
  G_1&=F+p_1Aa=-\frac{\zeta_3k_BT}{8\pi a^2}A-\frac{\zeta_3k_BT}{4\pi a^2}A\\
  &=-\frac{3\zeta_3k_BT}{8\pi a^2}\\
  G_2&=F+p_2Aa=0
  \end{aligned}
  $$

  （评分参考，据助教评分稿：$(\partial S/\partial T)_{Aa}$、$(\partial S/\partial a)_{TA}$、$(\partial S/\partial A)_{Ta}$、$S$、$G_1$、$G_2$ 各 1 分。）

  另解（助教评分稿，括号内为得分点）：

  $$
  \begin{aligned}
  TdS&=dU+p_1Ada+p_2adA\\
  &=d\Bigl(\frac{\pi^2(k_BT)^4}{15(\hbar c)^3}Aa\Bigr)+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3}\Bigr)Ada\\
  &\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\Bigr)adA\qquad\text{（1 分）}\\
  &=\frac{4\pi^2}{15}\frac{k_B^4T^3}{(\hbar c)^3}Aa\,dT+\frac{\pi^2}{15}\frac{(k_BT)^4}{(\hbar c)^3}Ada+\frac{\pi^2}{15}\frac{(k_BT)^4}{(\hbar c)^3}adA\\
  &\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3}\Bigr)Ada\\
  &\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\Bigr)adA\qquad\text{（2 分）}
  \end{aligned}
  $$

  $\Rightarrow dS\quad\Rightarrow S$（1 分）$\quad\Rightarrow G_1$（1 分），$G_2$（1 分）。

  3. 经典极限

  $$
  C_{Aa}=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{15(\hbar c)^3}Aa
  $$

  量子极限

  $$
  C_{Aa}=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T^2}{\pi(\hbar c)^2}A
  $$

  经典情况下热容和温度立方以及总体积 $V=Aa$ 成正比，量子极限下和温度平方以及面积成正比。差比来源与在量子极限，垂直于金属板方向的辐射被冻结，体系从三维变成二维。

  4.

  $$
  \begin{aligned}
  T&=\frac{1}{k_B}\Bigl(\frac{\pi(\hbar c)^2}{\zeta_3}\Bigr)^{1/3}\Bigl(\frac{U}{A}+\frac{\pi^2\hbar^2c}{720k_Ba^3}\Bigr)^{1/3}\\
  \Bigl(\frac{\partial S}{\partial T}\Bigr)_{Aa}&=\frac1T\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T}{\pi(\hbar c)^2}A\\
  \Bigl(\frac{\partial S}{\partial a}\Bigr)_{TA}&=\Bigl(\frac{\partial(p_1A)}{\partial T}\Bigr)_{Aa}=0\\
  \Bigl(\frac{\partial S}{\partial A}\Bigr)_{Ta}&=\Bigl(\frac{\partial(p_2a)}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T^2}{2\pi(\hbar c)^2}\\
  S&=\frac{3\zeta_3k_B^3T^2}{2\pi(\hbar c)^2}A\\
  &=\frac32k_BA\Bigl(\frac{\zeta_3}{\pi(\hbar c)^2}\Bigr)^{1/3}\Bigl(\frac{U}{A}+\frac{\pi^2\hbar^2c}{720k_Ba^3}\Bigr)^{2/3}
  \end{aligned}
  $$

- **三、** 磁系统的元功（系统对外做功）为 $dW=-HdM$，$H$ 为磁场，$M$ 为磁矩。

  1. 证明在稳定的磁系统中，$C_M\ge 0$。
  2. 在临界点（$T=T_c$，$H=0$），系统的热力学量具有奇异性，$\chi_T(T,H=0)=\bigl(\frac{\partial M}{\partial H}\bigr)_T=C|T-T_c|^{-\gamma}$，$M(T,H=0)=M_0|T-T_c|^{\beta}$，其中 $C$ 和 $D$ 为常数，$\beta$ 和 $\gamma$ 为临界指数，求 $T\simeq T_c$，$H=0$ 时 $C_H-C_M$。
  3. 在临界点附近，$C_H(T,H=0)=A|T-T_c|^{-\alpha}$，$A$ 为常数，$\alpha$ 是另一个临界指数。假设这些临界指数均大于零，利用系统的稳定条件，证明 Rushbrook 关系：$\alpha+2\beta+\gamma\ge 2$。

  **【解答】** （评分参考：分值分布 10/5/5。）

  1. 孤立系统中，总能量保持 $2U$，总磁矩保持 $2M$，达到平衡时熵 $S_T$ 极大。由此可以得到体系中所有位置温度相同。把系统均匀分成两个部分，每部分内能都是 $U$，磁矩为 $M$，熵为 $S=S(U,M)$，

  $$
  \begin{aligned}
  dS&=\frac1TdU+\frac HTdM\\
  S_T&=S(U,M)+S(U,M)=2S(U,M)
  \end{aligned}
  $$

  第一部分内能变为 $U+\delta U$，第二部分内能变为 $U-\delta U$，总熵改变量为

  $$
  \begin{aligned}
  0\ge\delta S_T&=S(U+\delta U,M)+S(U-\delta U,M)-2S(U,M)\\
  &=\frac{\partial^2S}{\partial U^2}\delta U^2=\Bigl(\frac{\partial 1/T}{\partial U}\Bigr)_M\Delta U^2=-\frac{1}{T^2}\Bigl(\frac{\partial T}{\partial U}\Bigr)_M\Delta U^2\\
  &=-\frac{1}{T^2C_M}\Delta U^2\\
  C_M&\ge 0
  \end{aligned}
  $$

  另解（助教评分稿，括号内为累计得分）：

  $$
  \begin{aligned}
  dU&=TdS+HdM\\
  dS&=\frac1TdU-\frac HTdM\qquad\text{（2 分）}
  \end{aligned}
  $$

  <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2023-spring-midterm-with-answers-fig-02.svg" alt="图 2" /></div>

  在系统内划分出一子系统；则 $S=S_1+S_2$ 且 $S_1\gg S_2$。考虑该系为孤立系统，则由熵判据，稳定平衡时：

  $$
  \Delta S=\Delta S_1+\Delta S_2<0\qquad\text{（熵取极大，虚变动使 $S$ 减小）}\qquad\text{（4 分）}
  $$

  $$
  \Delta S=\delta S+\frac12\delta^2S+\cdots\cdots
  $$

  平衡时 $\delta S=0$；现考察 $\delta^2S$。（6 分）

  $$
  \begin{gathered}
  \delta^2S=\delta^2S_1+\delta^2S_2\simeq\delta^2S_1\qquad\text{（因所有 $\delta^2S_1$ 中的 $S_1(U,V)$ 的 2 阶导都反比于物质的量）}\\
  \delta^2S=\Bigl(\frac{\partial^2S}{\partial U^2}\Bigr)_M(\delta U)^2+2\Bigl(\frac{\partial^2S}{\partial U\partial M}\Bigr)\delta U\delta M+\Bigl(\frac{\partial^2S}{\partial M^2}\Bigr)_U(\delta M)^2<0
  \end{gathered}
  $$

  则 $\bigl(\frac{\partial^2S}{\partial U^2}\bigr)_M<0$ 为 $\delta^2S<0$ 的必要不充分条件。（8 分）

  $$
  \frac{\partial^2S}{\partial U^2}=\frac{\partial}{\partial U}\Bigl(\frac1T\Bigr)_M=-\frac{1}{T^2}\Bigl(\frac{\partial T}{\partial U}\Bigr)_M=-\frac{1}{T^2C_M}<0
  $$

  $$
  C_M>0\qquad\text{（10 分）}
  $$

  若使用 $F$、$G$，则要特别注意，若将 $F$、$G$ 展开为 $\delta T$ 的级数则是错误的！！无法证明结论，原因是 $T$ 作为强度量无法用于判断平衡是否稳定！！！$\Delta F(U,V)>0$，$\Delta G(U,V)>0$ 则是可以的。

  2.

  $$
  \begin{aligned}
  dF&=-SdT+HdM\\
  C_H&=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_H=T\frac{\partial(S,H)}{\partial(T,H)}=T\frac{\partial(S,H)}{\partial(T,M)}\frac{\partial(T,M)}{\partial(T,H)}\\
  &=T\Bigl[\Bigl(\frac{\partial S}{\partial T}\Bigr)_M\Bigl(\frac{\partial H}{\partial M}\Bigr)_T-\Bigl(\frac{\partial S}{\partial M}\Bigr)_T\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigr]\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
  &=C_M+T\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
  &=C_M+T\frac{\partial(H,M)}{\partial(T,M)}\frac{\partial(H,M)}{\partial(T,M)}\frac{\partial(M,T)}{\partial(H,T)}\\
  &=C_M+T\frac{\partial(H,T)}{\partial(T,M)}\frac{\partial(H,M)}{\partial(H,T)}\Bigl[-\frac{\partial(H,M)}{\partial(H,T)}\Bigr]\\
  &=C_M+T\Bigl[\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]^2/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
  C_H-C_M&=T\Bigl[\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]^2/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\simeq\frac{4T_cM_0^2}{C}|T-T_c|^{2\beta-2+\gamma}
  \end{aligned}
  $$

  注：助教评分稿中此小问的结果写作 $C_H=C_M+\dfrac{M_0^2\beta^2}{C}T_c|T-T_c|^{2\beta-2+\gamma}$（5 分）。

  3. 由稳定性条件 $C_H\ge C_H-C_M$，以及临界点附近热容行为

  $$
  \begin{aligned}
  A|T-T_c|^{-\alpha}&\ge\frac{4T_cM_0^2}{C}|T-T_c|^{2\beta+\gamma-2}\\
  -\alpha&\le 2\beta+\gamma-2\\
  2&\le\alpha+2\beta+\gamma
  \end{aligned}
  $$

  （评分参考，据助教评分稿：写出 $C_H>C_H-C_M$ 累计 3 分，推出 $\alpha+2\beta+\gamma\ge 2$ 累计 5 分。）

- **四、** 考虑潮湿空气在大气层中上升的问题。地面上有一团空气，其温度 $T_0=300$ K，压强 $p_0$ 为一个大气压，水蒸汽的摩尔百分比为 $x$。把此气体当成是理想气体，其摩尔质量为 $m$，等压热容和等容热容的比值为 $\gamma=5/3$。在同等条件下，潮湿空气的密度低于干燥空气，因此潮湿空气会上升。假设气体上升过程是绝热的，且不考虑水蒸汽凝结成水，求此气体的压强和温度随高度的变化。（15 分）

  **【解答】** 

  $$
  \begin{aligned}
  &[p(z)-p(z+\Delta z)]A=Nmg\Rightarrow\frac{dp}{dz}A\Delta z=Nmg\\
  &\frac{dp}{dz}=-\frac{N}{A\Delta z}mg=-\frac{p}{RT}mg\Rightarrow\frac{dp}{p}=-\frac{mg}{RT}dz\\
  &const\equiv pV^\gamma=CpT/p^\gamma\Rightarrow p^{1-\gamma}T^\gamma\equiv const\\
  &(1-\gamma)p^{-\gamma}T^\gamma dp+\gamma p^{1-\gamma}T^{\gamma-1}dT=0\\
  &(\gamma-1)\frac{dp}{p}=\gamma\frac{dT}{T}\Rightarrow\frac{mg}{RT}dz=\frac{\gamma}{\gamma-1}\frac{dT}{T}\\
  &dT=-\frac{(\gamma-1)mg}{\gamma R}dz\Rightarrow T(z)=T_0-\frac{(\gamma-1)mg}{\gamma R}z\\
  &\frac{dp}{p}=-\frac{mg}{T_0-(1-\gamma^{-1})mgz/R}dz\\
  &\ln\frac{p}{p_0}=\ln\frac{mg/[T_0-(1-\gamma^{-1})mgz/R]}{mg/T_0}=-\ln\Bigl[1-(1-\gamma^{-1})mgz/(RT_0)\Bigr]
  \end{aligned}
  $$

  评分参考（助教评分稿，括号内为各步得分；注：$\gamma=\frac53$，$1-\frac1\gamma=\frac25$，$\frac{\gamma}{\gamma-1}=\frac52$）：

  1. $dp=-dn\,mg$（2 分）
  2. $dn=\dfrac{p}{RT}dz$（2 分）
  3. $\Rightarrow\dfrac{dp}{p}=-\dfrac{mg}{RT}dz$（2 分）
  4. 绝热 $pV^\gamma=\mathrm{Const}\Rightarrow p^{1-\gamma}T^\gamma=\mathrm{Const}$（3 分）
  5. $\Rightarrow(\gamma-1)\dfrac{dp}{p}=\gamma\dfrac{dT}{T}$（3 分）
  6. $\Rightarrow dT=-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{R}dz$（2 分）
  7. $\Rightarrow T(z)=T_0-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{R}z$（3 分）
  8. $\Rightarrow p(z)=p_0\Bigl(\dfrac{T(z)}{T_0}\Bigr)^{\frac{\gamma}{\gamma-1} }=p_0\Bigl(1-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{RT_0}z\Bigr)^{\frac{\gamma}{\gamma-1} }$（3 分）

- **五、** 温度为 $100^\circ$C 时，水的饱和蒸汽压为一个大气压。水变为蒸汽的潜热 $L=4\times10^4\,\mathrm{J/mol}$，$L$ 随温度变化可以忽略。假设水蒸汽为理想气体，并且水的摩尔体积远远小于水蒸汽的摩尔体积。（25 分）

  1. 求温度为 $T$ 时水的饱和蒸汽压为 $p^*(T)$。
  2. 把空气当成理想混合气体，在温度为 $T$，压强为 $p$ 时，空气中水蒸汽的化学势为 $\mu_v(T,p,x)=\mu_v^0(T,p)+RT\ln x$，其中 $x$ 是空气中水蒸汽的摩尔百分比。求能够凝结成水的压强和温度的关系。【提示：因为水摩尔体积很小，水的化学势 $\mu_w(T,p)\simeq\mu_w(T,p^*(T))$。】
  3. 利用第四题的结果，求绝热上升的潮湿空气中水蒸汽凝结为雨的高度。可以只列出方程，不求解。
  4. 同上一小题，有部分水蒸汽凝结为雨掉落后。如果这团空气下降到地面出，那么其温度会高于初始的温度 $T_0$。请解释这一现象。

  **【解答】** 1.

  $$
  \begin{aligned}
  &\mu_v(T,p^*)=\mu_w(T,p^*)\\
  &-s_vdT+v_vdp^*=-s_w+v_wdp^*\Rightarrow\frac{dp^*}{dT}=\frac{s_v-s_w}{v_v-v_w}=\frac{T(s_v-s_w)}{T(v_v-v_w)}=\frac{L}{T(v_v-v_w)}\\
  &v_v=\frac{RT}{p}\qquad v_w\simeq 0\\
  &\frac{dp^*}{dT}=\frac{Lp^*}{RT^2}\Rightarrow\ln\frac{p^*(T)}{p^*(T_v)}=\frac{L}{RT_v}-\frac{L}{RT}\\
  &p^*(T)=p^*(T_v)e^{\frac{L}{RT_v}-\frac{L}{RT} }\\
  &T_v=100^\circ C=373K,\ p_V^*=p_0=1atm
  \end{aligned}
  $$

  2.

  $$
  \begin{aligned}
  &\mu_v(T,p,x)=\mu_v(T,p)+RT\ln x\\
  &\mu_v(T,p_x^*,x)=\mu_v(T,p_x^*)+RT\ln x=\mu_w(T,p_x^*)=\mu_w(T,p^*)=\mu_v(T,p^*)\\
  &xp_x^*(T)=p^*(T)\Rightarrow p_x^*(T)=p^*(T)/x
  \end{aligned}
  $$

  3. 开始凝结出水时，满足 $p=p^*(T)/x$，以及

  $$
  \begin{aligned}
  \ln\frac{p}{p_0}&=\frac{\gamma}{\gamma-1}\ln\Bigl(\frac{T}{T_0}\Bigr)&T_0&=300K\\
  \ln\frac{p}{p_0}&=\ln\frac{p^*(T)}{xp_0}=\frac{L}{RT_v}-\frac{L}{RT}-\ln x
  \end{aligned}
  $$

  连立求解这两个方程，得到 $T$，再利用

  $$
  z=\frac{RT\gamma(T_0-T)}{(\gamma-1)mg}
  $$

  得到高度 $z$。（助教评分稿中此式分子的 $T$ 被涂去，即 $z=\dfrac{R\gamma(T_0-T)}{(\gamma-1)mg}$。）

  4. 水蒸汽凝结成水之后释放热（潜热），温度升高。因此下降之后温度高于原始温度。

  （评分参考，据助教评分稿批注：第 1 小问三段推导各 2 分，最后一段也可给出数值解；第 2 小问只写出（猜出）$p_x^*/p^*=x$ 得 1 分，其余 5 分，平衡条件 2 分，批注推导为 $\mu_v(T,p_x^*)-\mu_v(T,p^*)=\int\frac{RT}{p}dp=RT\ln\frac{p_x^*}{p^*}$；第 3 小问 $\ln\frac{p}{p_0}=\frac{\gamma}{\gamma-1}\ln\bigl(\frac{T}{T_0}\bigr)$ 得 1 分（由第四题结果，$p=p_0\bigl(1-\frac25\frac{mgz}{RT_0}\bigr)^{5/2}$，$T=T_0-\frac25\frac{mgz}{R}$），$z$ 的表达式得 2 分，剩余 4 分（代入 $xp_x^*=p^*(T)$ 关系）。）
