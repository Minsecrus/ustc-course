---
title: "2021 年春季学期热力学与统计物理（A）期中试卷参考解答"
---

# 2021 年春季学期热力学与统计物理（A）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2021-spring-midterm) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2021-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{align*}
V_i &amp;= \Bigl(\frac{\partial G}{\partial p}\Bigr)_{T,N_1,N_2}=\frac{NRT}{p}\\
V_f &amp;= \frac{N_1RT}{p}+\frac{N_2RT}{p}=\frac{NRT}{p}\\
\Delta V &amp;= V_f-V_i=0
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
S_i &amp;= -\Bigl(\frac{\partial G}{\partial T}\Bigr)_{p,N_1,N_2}=N_1s_1^0+N_2s_2^0-NR(x_1\ln x_1+x_2\ln x_2)\\
S_f &amp;= N_1s_1^0+N_2s_2^0\\
\Delta S &amp;= NR(x_1\ln x_1+x_2\ln x_2)
\end{align*}</span></p>
<p>3. <span class="tex-math tex-display">\begin{align*}
G_i &amp;= N_1[g_1+RT\ln x_1]+N_2[g_2+RT\ln x_2]\\
G_f &amp;= N_1g_1+N_2g_2\\
\Delta G &amp;= G_f-G_i=-N_1RT\ln x_1-N_2RT\ln x_2=-NRT(x_1\ln x_1+x_2\ln x_2)
\end{align*}</span></p>
<p>4. <span class="tex-math">x_1,x_2&lt;1\Rightarrow\Delta G&gt;0</span>，等压等温下，自发过程使得自由能变小。而 CO<span class="tex-math">_2</span> 分离前后，自由能变大，因此不可能自发发生。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>1. 1、等温膨胀；2、绝热膨胀；3、等温压缩；4、绝热压缩。图略。</p>
<p>2. <span class="tex-math tex-display">\begin{align*}
p &amp;= \frac{RT}{V-b}-\frac{a}{V^2}\\
\Delta Q_1 &amp;= T_1\Delta S=T_1\int_{V_1}^{V_2}\Bigl(\frac{\partial S}{\partial V}\Bigr)_T dV=T_1\int_{V_1}^{V_2}\Bigl(\frac{\partial p}{\partial T}\Bigr)_V dV\\
&amp;= T_1\int_{V_1}^{V_2}\frac{R}{V-b}dV=RT_1\ln\frac{V_2-b}{V_1-b}
\end{align*}</span></p>
<p>3. 工作效率为 <span class="tex-math tex-display">\begin{align*}
\eta &amp;= 1-\frac{T_2}{T_1}=\frac{T_1-T_2}{T_1}\\
W &amp;= \eta Q_1=R(T_1-T_2)\ln\frac{V_2-b}{V_1-b}
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{align*}
dF &amp;= -SdT-pdV\\
u(T) &amp;= \Bigl(\frac{\partial U}{\partial V}\Bigr)_T=\Bigl(\frac{\partial(F+TS)}{\partial V}\Bigr)_T=\Bigl(\frac{\partial F}{\partial V}\Bigr)_T+T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\\
&amp;= -p+T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V=-\frac{u}{3}+\frac{T}{3}\frac{du}{dT}\\
\frac{du}{dT} &amp;= 4u\Rightarrow u=aT^4\\
U(T,V) &amp;= aT^4V
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
C_V &amp;= \Bigl(\frac{\partial U}{\partial T}\Bigr)_V=4aT^3V\\
S(T,V) &amp;= S(T=0,V)+\int_0^T\frac{C_V(\tau,V)}{\tau}d\tau=0+\int_0^T4a\tau^2Vd\tau\\
&amp;= \frac{4a}{3}T^3V
\end{align*}</span> 因此如果粒子数 <span class="tex-math">N\propto T^3V</span> 保持不变，那么熵也保持不变。也就是说在光子和物质脱耦合之后背景辐射可以看成是绝热膨胀。</p>
<p>3. <span class="tex-math tex-display">\begin{align*}
V_iT_i^3 &amp;= V_fT_f^3\\
\frac{V_f}{V_i} &amp;= \Bigl(\frac{T_i}{T_f}\Bigr)^3=10^9
\end{align*}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{align*}
g(V) &amp;= \Bigl(\frac{\partial p}{\partial T}\Bigr)_V=\frac{\partial(p,V)}{\partial(T,V)}=\frac{\partial(p,T)}{\partial(T,V)}\frac{\partial(p,V)}{\partial(p,T)}\\
&amp;= -\Bigl(\frac{\partial p}{\partial V}\Bigr)_T\Bigl(\frac{\partial V}{\partial T}\Bigr)_p=\frac{1}{V}\Bigl(\frac{\partial V}{\partial T}\Bigr)_p\Big/\Bigl[-\frac{1}{V}\Bigl(\frac{\partial V}{\partial p}\Bigr)_T\Bigr]\\
&amp;= \beta/\kappa_T
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
dF &amp;= -SdT-pdV\\
dU &amp;= \Bigl(\frac{\partial U}{\partial T}\Bigr)_V dT+\Bigl(\frac{\partial U}{\partial V}\Bigr)_T dV=C_VdT+\Bigl(\frac{\partial(F+TS)}{\partial V}\Bigr)_T dV\\
&amp;= C_VdT+\Bigl[\Bigl(\frac{\partial F}{\partial V}\Bigr)_T+T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\Bigr]dV\\
&amp;= C_VdT+\Bigl[-p+T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\Bigr]dV=C_VdT+[-(f+Tg)+Tg]dV\\
&amp;= C_VdT-fdV\\
U &amp;= U_0+C_V(T-T_0)-\int_{V_0}^V fdV
\end{align*}</span></p>
<p>3. <span class="tex-math tex-display">\begin{align*}
U_s &amp;= U+C_V(T_s-T)-\int_V^{V_s}fdV\\
U_s-U &amp;= C_V(T_s-T)-\int_V^{V_s}fdV\\
&amp;= \frac{1}{2}(V_s-V)(p_s+p)\\
T_s &amp;= T+\frac{(V_s-V)(p_s+p)}{2C_V}+\frac{1}{C_V}\int_V^{V_s}fdV\\
p_s &amp;= f(V_s)+T_sg(V_s)=f(V_s)+\Bigl[T+\frac{(V_s-V)(p_s+p)}{2C_V}+\frac{1}{C_V}\int_V^{V_s}fdV\Bigr]g(V_s)\\
&amp;= f(V_s)+\Bigl[T+\frac{(V_s-V)p}{2C_V}+\frac{1}{C_V}\int_V^{V_s}fdV\Bigr]g(V_s)+\frac{(V_s-V)g(V_s)}{2C_V}p_s
\end{align*}</span> <span class="tex-math tex-display">p_s=\frac{f(V_s)+\Bigl[T+\frac{(V_s-V)p}{2C_V}+\frac{1}{C_V}\int_V^{V_s}fdV\Bigr]g(V_s)}{1-(V_s-V)g(V_s)/(2C_V)}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{align*}
dG &amp;= -SdT+Vdp\\
-S_W\Delta T+V_W\Delta p &amp;= -S_I\Delta T+V_I\Delta p\\
\frac{\Delta p}{\Delta T} &amp;= \frac{S_W-S_I}{V_W-V_I}=\frac{T(S_W-S_I)}{T(M/\rho_W-M/\rho_I)}\\
&amp;= \frac{L}{TM(1/\rho_W-1/\rho_I)}
\end{align*}</span></p>
<p>2. 一般液体凝固后密度变大，熔点变高。当温度略低于常压的熔点后，表面液体凝固，在重力作用下沉到液体底部。底部的压强较大，熔点相应较高，因此沉落之后的固体不会熔化，仍然保持固体状态。而液体表面保持在常压，可以继续凝固。因此只要温度略微低于常压下的熔点，所有液体都会凝固。</p>
<p>3. 对于水来说，凝固后密度变大，熔点变低。表面部分的水凝固成冰之后，浮在水面，使得水面压强变大。当冰厚度足够大时，熔点低于环境温度后，剩下的水就不会继续凝固。</p>
<p>4. 冰的厚度为 <span class="tex-math">h</span>，水面的压强变大 <span class="tex-math">\Delta p=\rho_Igh</span>， <span class="tex-math tex-display">\begin{align*}
\rho_Igh &amp;= \Delta p=\frac{L\Delta T}{TM(1/\rho_W-1/\rho_I)}\\
h &amp;= \frac{L\Delta T}{gTM(\rho_I/\rho_W-1)}
\end{align*}</span></p>
</dd>
</dl>
</div>
