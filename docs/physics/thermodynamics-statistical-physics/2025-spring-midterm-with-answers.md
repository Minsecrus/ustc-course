---
title: "2025 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2025 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2025-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-midterm.pdf)

</div>

- **一、** 天然橡胶是一种高分子材料，其力学性质主要由熵改变驱动的。实验上发现在保持拉力 $f$ 不变时，橡胶棒长度 $L$ 随温度 $T$ 增加而减小，这种现象被称为 Gough-Joule 效应 [提示：系统对外做的元功表达式为 $dW=-fdL$。]

  1. 利用热力学系统的稳定性条件，证明达到热力学平衡态后 $\left(\frac{\partial S}{\partial T}\right)_L>0$ 以及 $\left(\frac{\partial f}{\partial L}\right)_T>0$。

     **【解答】** 把系统分为相同的两个部分，$U_1=U_2=U/2$，$S_1=S_2=S/2$，$L_1=L_2=L/2$，这两部分达到平衡时满足

     $$
     dU_i=TdS_i+fdL_i\qquad\qquad i=1,2
     $$

     由稳定性条件，保持 $S,L$ 不变时，系统达到稳定平衡态，$U$ 极小。假设 $S_1$ 变为 $S_1+\Delta S$，$L_1$ 变为 $L_1+\Delta L$，那么 $S_2,L_2$ 相应变为 $S_2-\Delta S$，$L_2-\Delta S$（原文如此）。系统总能量改变为

     $$
     \begin{aligned}
     \Delta U&=\frac12\Big[\frac{\partial^2U_1}{\partial S_1^2}+\frac{\partial^2U_2}{\partial S_2^2}\Big]\Delta S^2+\frac12\Big[\frac{\partial^2U_1}{\partial L_1^2}+\frac{\partial^2U_2}{\partial L_2^2}\Big]\Delta L^2\\
     &\quad+\Big[\frac{\partial^2U_1}{\partial S_1\partial L_1}+\frac{\partial^2U_2}{\partial S_2\partial L_2}\Big]\Delta L\Delta S\\
     &=\frac{\partial^2U}{\partial S^2}\Delta S^2+\frac{\partial^2U}{\partial L^2}\Delta L^2+2\frac{\partial^2U}{\partial L\partial S}\Delta L\Delta S
     \end{aligned}
     $$

     要求平衡时系统达到 $U$ 极小，那么任何对平衡的偏离都会导致 $U$ 变大，即 $\Delta U>0$，因此

     $$
     \begin{gathered}
     0<\frac{\partial^2U}{\partial S^2}=\Big(\frac{\partial T}{\partial S}\Big)_L\\
     0<\frac{\partial^2U}{\partial L^2}=\Big(\frac{\partial f}{\partial L}\Big)_S
     \end{gathered}
     $$

     同理，保持温度和总长度 $L$ 不变时，系统稳定平衡时 $F$ 极小。同样把系分为两个相同的部分，$L_1=L_2=L/2$。做改变 $L_1\Rightarrow L_1+\Delta L$，$L_2=L_2-\Delta L$，自由能变动为

     $$
     \begin{gathered}
     dF=-SdT+fdL\\
     \Delta F=\frac{\partial^2F}{\partial L^2}\Delta L^2>0
     \end{gathered}
     $$

     因此

     $$
     \frac{\partial^2F}{\partial L^2}=\Big(\frac{\partial f}{\partial L}\Big)_T>0
     $$

  2. 利用 Gough-Joule 效应判断保持温度不变时，橡胶棒的熵是棒长 $L$ 增函数还是减函数？熵和拉力 $f$ 的关系呢？

     **【解答】** 

     $$
     \begin{aligned}
     dU=TdS+fdL\qquad&\Rightarrow dF=-SdT+fdL\\
     \Big(\frac{\partial S}{\partial L}\Big)_T=-\Big(\frac{\partial f}{\partial T}\Big)_L=-\frac{\partial(f,L)}{\partial(T,L)}&=-\frac{\partial(f,L)}{\partial(f,T)}\frac{\partial(f,T)}{\partial(T,L)}\\
     &=\Big(\frac{\partial L}{\partial T}\Big)_f\Big(\frac{\partial f}{\partial L}\Big)_T
     \end{aligned}
     $$

     因为 $\left(\frac{\partial L}{\partial T}\right)_f<0$，因此 $\left(\frac{\partial S}{\partial L}\right)_T<0$，所以等温下，熵是棒长 $L$ 的减函数。

     $$
     \Big(\frac{\partial S}{\partial f}\Big)_T=\frac{\partial(S,T)}{\partial(f,T)}=\frac{\partial(S,T)}{\partial(L,T)}\frac{\partial(L,T)}{\partial(f,T)}=\Big(\frac{\partial S}{\partial L}\Big)_T\Big/\Big(\frac{\partial f}{\partial L}\Big)_T<0
     $$

     因此等温下，熵也是拉力 $f$ 的减函数。

  3. 利用 Gough-Joule 效应解释快速（即绝热）拉伸橡胶棒时温度升高这个现象。

     **【解答】** 

     $$
     \Big(\frac{\partial T}{\partial L}\Big)_S=\frac{\partial(T,S)}{\partial(L,S)}=\frac{\partial(T,S)}{\partial(T,L)}\frac{\partial(T,L)}{(L,S)}=-\Big(\frac{\partial S}{\partial L}\Big)_T\Big/\Big(\frac{\partial S}{\partial T}\Big)_L>0
     $$

     因此绝热拉伸时，温度上升。

  4. 假设橡胶棒的拉力和长度的关系可以近似为 $f=AT\left(\frac{L}{L_0}-\frac{L_0^2}{L^2}\right)$，其中 $A>0$ 为常数，$L_0=L_0(T)$ 是外力为零时的自然长度，并且拉力为零时的热容为 $C(T)$，求熵的表达式 $S(T,L)$。

     **【解答】** 

     $$
     \begin{aligned}
     C(T)&=T\Big(\frac{\partial S}{\partial T}\Big)_f\Big|_{f=0}\\
     S(T,L_0)&=S(T,f=0)=S_0+\int_{T_0}^T\frac{C(\tau)}{\tau}d\tau
     \end{aligned}
     $$

     $$
     \begin{aligned}
     \Big(\frac{\partial S}{\partial L}\Big)_T&=-\Big(\frac{\partial f}{\partial T}\Big)_L=A\Big(\frac{L}{L_0}-\frac{L_0^2}{L^2}\Big)-AT\Big(\frac{L}{L_0^2}+2\frac{L_0}{L^2}\Big)L_0'\\
     S(T,L)&=S(T,L_0)+\int_{L_0}^LA\Big(\frac{l}{L_0}-\frac{L_0^2}{l^2}\Big)-AT\Big(\frac{l}{L_0^2}+2\frac{L_0}{l^2}\Big)L_0'dl\\
     &=S(T,L_0)+A\Big[\frac{L^2-L_0^2}{2L_0}+L_0^2\Big(\frac1L-\frac1{L_0}\Big)\Big]\\
     &\quad-AT\Big[\frac{L^2-L_0^2}{2L_0^2}-2L_0\Big(\frac1L-\frac1{L_0}\Big)\Big]L_0'\\
     &=S(T,L_0)+A\Big(\frac{L^2}{2L_0}+\frac{L_0^2}{L}\Big)-AT\Big(\frac{L^2}{2L_0^2}-\frac{2L_0}{L}\Big)L_0'-\frac{3AL_0}{2}-\frac{3ATL_0'}{2}
     \end{aligned}
     $$

- **二、** Gr\"uneisen 常数，也被称为 Gr\"uneisen 参数、Gr\"uneisen 比例等，是德国物理学家 Eduard Gr\"uneisen 为了描述声子对晶格热膨胀系数的贡献而引入的一个无量纲参数，其原始定义是 $\Gamma=V\left(\frac{\partial p}{\partial U}\right)_V$。其后在包括流体、高压系统和宇宙学等众多不同领域都有应用。为了适应不同情况，科学家引入了很多号称是互相等价的表达式。下面是从各种文献中摘抄出来的几个表达式，请验证这些表达式是否都和原始表达式等价。如果有不等价的，请列出不等价式子的标号。

  | \textcircled{\small 1}\,$\dfrac{\alpha V}{\kappa_TC_V}$ | \textcircled{\small 2}\,$\dfrac{1}{\kappa_ST}\Big(\dfrac{\partial T}{\partial p}\Big)_S$ |
  | --- | --- |
  | \textcircled{\small 3}\,$V\Big(\dfrac{\partial S}{\partial V}\Big)_T\Big/\Big(\dfrac{\partial S}{\partial T}\Big)_V$ | \textcircled{\small 4}\,$\dfrac{\alpha}{C_p}$ |

  其中 $\alpha=\frac1V\left(\frac{\partial V}{\partial T}\right)_p$，$\kappa_T=-\frac1V\left(\frac{\partial V}{\partial p}\right)_T$ 和 $\kappa_S=-\frac1V\left(\frac{\partial V}{\partial p}\right)_S$ 分别是膨胀系数，等温压缩系数和绝热压缩系数。

  **【解答】** 

  $$
  \begin{aligned}
  \Gamma&=V\Big(\frac{\partial p}{\partial U}\Big)_V=V\frac{\partial(p,V)}{\partial(U,V)}=V\frac{\partial(p,V)}{\partial(T,V)}\partial(U,V)=V\frac{\partial(p,V)}{\partial(p,T)}\frac{\partial(p,T)}{\partial(T,V)}\Big/\Big(\frac{\partial U}{\partial T}\Big)_V\\
  &=-V\Big(\frac{\partial V}{\partial T}\Big)_p\Big/\Big[\Big(\frac{\partial V}{\partial p}\Big)_TC_V\Big]=\frac{V\alpha}{\kappa_TC_V}=\text{\textcircled{\small 1} }
  \end{aligned}
  $$

  $$
  \begin{aligned}
  \text{\textcircled{\small 2} }&=\frac{1}{T\kappa_S}\Big(\frac{\partial T}{\partial p}\Big)_S=\frac1T(-V)\Big(\frac{\partial p}{\partial V}\Big)_S\Big(\frac{\partial T}{\partial p}\Big)_S=\frac{-V}{T}\frac{\partial(p,S)}{\partial(V,S)}\frac{\partial(T,S)}{\partial(p,S)}=-\frac VT\frac{\partial(T,S)}{\partial(V,S)}\\
  &=-\frac VT\frac{\partial(T,S)}{\partial(p,V)}\frac{\partial(p,V)}{\partial(U,V)}\frac{\partial(U,V)}{\partial(V,S)}=-\frac VT\Big(\frac{\partial p}{\partial U}\Big)_V(-)T=\Gamma
  \end{aligned}
  $$

  $$
  \text{\textcircled{\small 3} }=V\frac{\partial(S,T)}{\partial(V,T)}\frac{\partial(T,V)}{\partial(S,V)}=-V\frac{\partial(S,T)}{\partial(S,V)}=-V\frac{\partial(T,S)}{\partial(V,S)}=T\Gamma\neq\Gamma
  $$

  $$
  \begin{aligned}
  \text{\textcircled{\small 4} }&=\frac{\alpha}{C_p}=\frac1V\frac{\partial(V,p)}{\partial(T,p)}\frac1T\frac{\partial(T,p)}{\partial(S,p)}=\frac{1}{VT}\frac{\partial(V,p)}{\partial(S,p)}=\frac{1}{VT}\frac{\partial(S,T)}{\partial(S,p)}\\
  &=\frac{1}{VT}\frac{\partial(S,T)}{\partial(S,V)}\frac{\partial(S,V)}{\partial(S,p)}=-\frac{\Gamma}{V^2}\Big(\frac{\partial V}{\partial p}\Big)_S=\frac{\Gamma}{V\kappa_S}\neq\Gamma
  \end{aligned}
  $$

- **三、** 在 $T$-$p$ 相图上，气液相变的边界线终止于临界点 $T_c,p_c$。临界点之外的区间（$T>T_c$，$p>p_c$）称为超临界区，通常认为在超临界区气体和液体不可区分，统称为超临界流体。最近有物理学家提出在超临界区还可以进一步分为类气体和类液体区间，二者的边界被称为 Widom 线，由等压热容的极大值决定。利用 van der Waals（vdW）流体来研究 Widom 线。假设一摩尔 vdW 流体的状态方程为

  $$
  \Big(p+\frac{a}{V^2}\Big)(V-b)=RT
  $$

  1. 用 $a,b$ 表示临界点位置 $T_c$，$p_c$ 和 $V_c$，并证明以 $p_c$、$V_c$ 和 $T_c$ 为压强、体积和温度单位时，vdW 状态方程可以统一写成如下无量纲形式

     $$
     \Big(p+\frac{3}{V^2}\Big)\Big(V-\frac13\Big)=\frac{8T}{3}
     $$

     以下计算均在无量纲形式下进行。

     **【解答】** 临界点

     $$
     \begin{aligned}
     0&=\Big(\frac{\partial p}{\partial V}\Big)_T=-\frac{RT}{(V-b)^2}+\frac{2a}{V^3}\\
     0&=\Big(\frac{\partial^2p}{\partial V^2}\Big)_T=\frac{2RT}{(V-b)^3}-\frac{6a}{V^4}\\
     \frac{V-b}{2}&=\frac V3\qquad\qquad\Rightarrow\qquad\qquad V_c=3b\\
     T_C&=\frac{8a}{27bR}\\
     p_c&=\frac{a}{27b^2}
     \end{aligned}
     $$

     $$
     \begin{aligned}
     \frac{p}{p_c}&=\frac{RT_c}{p_cV_c}\frac{(T/T_c)}{(V/V_c-b/V_c)}-\frac{a}{p_cV_c^2}\frac{1}{(V/V_c)^2}\\
     &=\frac{8(T/T_c)}{3(V/V_c)-1}-\frac{3}{(V/V_c)^2}
     \end{aligned}
     $$

  2. 当压强趋于零时，流体等容热容为常数 $C$。求在超临界区等压热容的表达式。

     **【解答】** 

     $$
     \begin{aligned}
     dF&=-SdT-pdV\\
     \Big(\frac{\partial C_V}{\partial V}\Big)_T&=T\frac{\partial^2S}{\partial V\partial T}=T\frac{\partial^2S}{\partial T\partial V}=T\Big(\frac{\partial^2p}{\partial T^2}\Big)_V=0\Rightarrow C_V\equiv C\\
     C_p&=T\Big(\frac{\partial S}{\partial T}\Big)_p=T\frac{\partial(S,p)}{\partial(T,p)}=T\frac{\partial(S,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
     &=T\Big[\Big(\frac{\partial S}{\partial T}\Big)_V\Big(\frac{\partial p}{\partial V}\Big)_T-\Big(\frac{\partial S}{\partial V}\Big)_T\Big(\frac{\partial p}{\partial T}\Big)_V\Big]\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
     &=C_V-T\Big(\frac{\partial p}{\partial T}\Big)_V^2\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
     &=C-T\frac{64}{(3V-1)^2}\Big/\Big[-24T/(3V-1)^2+6/V^3\Big]\\
     &=C+\frac{32T}{12T-3(3V-1)^2/V^3}=C+\frac83\frac{T}{T-(3V-1)^2/(4V^3)}
     \end{aligned}
     $$

  3. 保持温度 $T$ 不变，在超临界区求 $C_p$ 极大时的压强值，由此得到 Widom 线的表达式。

     **【解答】** Widom line

     $$
     0=\Big(\frac{\partial C_p}{\partial p}\Big)_T=\frac{\partial(C_p,T)}{\partial(p,T)}=\frac{\partial(C_p,T)}{\partial(V,T)}\frac{\partial(V,T)}{\partial(p,T)}=\Big(\frac{\partial C_p}{\partial V}\Big)_T\Big/\Big(\frac{\partial p}{\partial V}\Big)_T
     $$

     在超临界区 $\left(\frac{\partial p}{\partial V}\right)_T$ 有限且不为零，因此上式等价为

     $$
     \begin{aligned}
     0&=\Big(\frac{\partial C_p}{\partial V}\Big)_T=\frac83\frac{T}{[T-(3V-1)^2/V^3]^2}\Big[\frac{6(3V-1)}{V^3}-\frac{3(3V-1)^2}{V^4}\Big]\\
     0&=\Big[\frac{6(3V-1)}{V^3}-\frac{3(3V-1)^2}{V^4}\Big]\qquad\qquad\Rightarrow\qquad\qquad V_W=1\\
     p_W&=\frac{8T_W}{3V_W-1}-\frac{3}{V_W^2}=4T_W-3
     \end{aligned}
     $$

     Widom line 另一种算法

     $$
     \begin{aligned}
     dG&=-SdT+Vdp\\
     0&=\Big(\frac{\partial C_p}{\partial p}\Big)_T=T\frac{\partial^2S}{\partial p\partial T}=T\frac{\partial^2S}{\partial T\partial p}=-T\Big(\frac{\partial^2V}{\partial T^2}\Big)_p\\
     \alpha&=-\Big(\frac{\partial V}{\partial T}\Big)_p=-\frac{\partial(V,p)}{\partial(T,p)}=-\frac{\partial(V,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
     &=\Big(\frac{\partial p}{\partial T}\Big)_V\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
     0&=\Big(\frac{\partial\alpha}{\partial T}\Big)_p=\frac{\partial(\alpha,p)}{\partial(T,p)}=\frac{\partial(\alpha,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
     0&=\frac{\partial(\alpha,p)}{\partial(T,V)}=\Big(\frac{\partial\alpha}{\partial T}\Big)_V\Big(\frac{\partial p}{\partial V}\Big)_T-\Big(\frac{\partial\alpha}{\partial V}\Big)_T\Big(\frac{\partial p}{\partial T}\Big)_V\\
     &=\frac{\partial^2p}{\partial T^2}-\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\frac{\partial^2p}{\partial T\partial V}-\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\frac{\partial^2}{\partial T\partial V}+\left[\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\right]^2\frac{\partial^2p}{\partial V^2}\\
     &=\frac{\partial^2p}{\partial T^2}-2\alpha\frac{\partial^2p}{\partial T\partial V}+\alpha^2\frac{\partial^2p}{\partial V^2}\\
     0&=-\frac2\alpha\frac{\partial^2p}{\partial T\partial V}+\frac{\partial^2p}{\partial V^2}\\
     &=-2\frac{\frac{-24T}{(3V-1)^2}+\frac{6}{V^3} }{8/(3V-1)}\frac{-24}{(3V-1)^2}+\frac{144T}{(3V-1)^3}-\frac{18}{V^4}\\
     &=6\Big[-\frac{24T}{(3V-1)^3}+\frac{6}{V^3(3V-1)}\Big]+\frac{144T}{(3V-1)^3}-\frac{18}{V^4}\\
     0&=\frac{2}{3V-1}-\frac1V\Rightarrow V_W=1\\
     p_W&=\frac{8T_W}{3V_W-1}-\frac{3}{V_W^2}=4T_W-3
     \end{aligned}
     $$

  4. 在非常靠近临界点时，可以用热力学方法求出 vdW 流体的气液边界线的斜率为 4。利用上小题结果，是否可以把 Widom 线看成是气液边界线的延续？

     **【解答】** 临界点下点变线（原文如此）经过临界点，斜率为 4；临界点以上的 Widom 线也经过临界点，斜率也是 4。因此 Widom 线可以看成是相变线的延续。

- **四、** 二氧化碳分子可以溶于水中形成溶液。当溶液中二氧化碳的浓度为 $x$ 时，其化学势为 $\mu^s(T,p,x)=\mu^c(T,p)+RT\ln x$，其中 $\mu^c(T,p)$ 为温度为 $T$，压强为 $p$ 时的溶液中二氧化碳的标准化学势。$\mu^c$ 随压强变动比较小。

  1. 计算气体状态下二氧化碳的化学势随压强的变化，假设气体状态的二氧化碳可以当作理想气体。

     **【解答】** 

     $$
     \begin{aligned}
     d\mu&=-sdT+vdp\\
     \mu(T,p)&=\mu(T,p_0)+\int_{p_0}^pvdp=\mu(T,p_0)+\int_{p_0}^p\frac{RT}{p}dp\\
     &=\mu(T,p_0)+RT\ln p-RT\ln p_0=\mu_0(T)+RT\ln p
     \end{aligned}
     $$

  2. 求二氧化碳的溶解度（即二氧化碳气体和溶液共存时的溶液浓度）和压强的关系。

     **【解答】** 达到平衡时，二氧化碳在不同部分的化学势相同，因此

     $$
     \begin{aligned}
     &\mu(T,p)=\mu_0(T)+RT\ln p=\mu^s(T,p,x)=\mu^c(T,p)+RT\ln x\\
     &RT\ln x=\mu_0(T)-\mu^c(T,p)+RT\ln p\\
     &x_i=pe^{[\mu_0(T)-\mu_i^c(T,p)]/(RT)}
     \end{aligned}
     $$

  3. 利用这个结果解释打开一个密封的汽水瓶时会有气泡从汽水中冒出来这个现象。

     **【解答】** 由于 $\mu^c$ 随压强变化比较小，因此溶解度和近乎压强成正比。打开密封汽水后气压减小，溶解度减小。因此二氧化碳会从溶液中分离出来，由此产生气泡。

- **五、** 考虑磁场对水的相变温度的影响。外加磁场后，Gibbs 自由能改变量为 $dG=-SdT+Vdp-\mu_0VMdH$，其中 $S$ 为熵，$T$ 为温度，$p$ 为压强，$H$ 为外加磁场强度，$M$ 为磁矩密度，$V$ 为系统体积。在标准条件（温度约为零摄氏度、压强约为标准大气压）附近，水为具有抗磁性，$M=\chi H$。固、液和气相时磁化率 $\chi$ 分别为 $\chi_i$，$i=S,L,G$。$\chi_i$ 可近似看成常数，并且 $\chi_i<0$。

  1. 假设冰和水的摩尔体积 $V_S$ 和 $V_L$，以及熔化潜热 $L_{SL}$ 为常数。保持压强不变时，求冰的熔点改变量 $\Delta T$ 和磁场 $H$ 的关系，准确到 $H$ 的最低阶非零项。

     **【解答】** 

     $$
     \begin{gathered}
     d\mu_i=-S_idT+V_idp-\mu_0V_iM_idH\\
     \Delta\mu_i=-S_i\Delta T+V_i\Delta p-\mu_0V_iM_iH
     \end{gathered}
     $$

     等压、固体-液体共存时

     $$
     \begin{aligned}
     &-S_SdT-\mu_0V_SM_SdH=-S_LdT-\mu_0V_LM_LdH\\
     &dT=-\mu_0\frac{V_LM_L-V_SM_S}{S_L-S_S}dH=-\mu_0\frac{V_L\chi_L-V_S\chi_S}{S_L-S_L}HdH\\
     &\Delta T=-\mu_0\frac{T(V_L\chi_L-V_S\chi_S)}{2L_{LS} }H^2
     \end{aligned}
     $$

  2. 假设水蒸汽可以看成为理想气体，并且相变潜热均可视为常数。求水三相点的温度改变量 $\Delta T$ 和磁场的关系，同样准确到 $H$ 的最低阶非零项。

     **【解答】** 三相点

     $$
     \begin{aligned}
     &-S_SdT+V_Sdp-\mu_0V_SM_SdH=-S_LdT+V_Ldp-\mu_0V_LM_LdH\\
     &-S_SdT+V_Sdp-\mu_0V_SM_SdH=-S_GdT+V_Gdp-\mu_0V_GM_GdH\\
     &(S_L-S_S)\frac{dT}{dH}-(V_L-V_S)\frac{dp}{dH}=-\mu_0(V_LM_L-V_SM_S)\\
     &(S_G-S_S)\frac{dT}{dH}-(V_G-V_S)\frac{dp}{dH}=-\mu_0(V_GM_G-V_SM_S)\\
     &\frac{dT}{dH}=-\mu_0\frac{(V_G-V_S)(V_LM_L-V_SM_S)-(V_L-V_S)(V_GM_G-V_SM_S)}{(S_L-S_S)(V_G-V_S)-(S_G-S_S)(V_L-V_S)}\\
     &\Delta T=-\mu_0\frac{(V_G-V_S)(V_L\chi_L-V_S\chi_S)-(V_L-V_S)(V_G\chi_G-V_S\chi_S)}{2[(S_L-S_S)(V_G-V_S)-(S_G-S_S)(V_L-V_S)]}H^2
     \end{aligned}
     $$
