---
title: "2021 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2021 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2021-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2021-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>把 CO<span class="tex-math">_2</span> 和空气当成两种不同的理想气体，由 <span class="tex-math">N_1</span> 摩尔 CO<span class="tex-math">_2</span> 和 <span class="tex-math">N_2</span> 摩尔的空气组成的混合气体的 Gibbs 自由能为 <span class="tex-math tex-display">G(T,p,N_1,N_2)=N[x_1\mu_1(T,p,x_1)+x_2\mu_2(T,p,x_2)],</span> 其中 <span class="tex-math">N=N_1+N_2</span> 为混合气体的总摩尔数，<span class="tex-math">x_i=N_i/N</span> 和 <span class="tex-math">\mu_i</span> 分别是混合后第 <span class="tex-math">i</span> 种气体的摩尔比例和化学势， <span class="tex-math tex-display">\mu_i(T,p,x_i)=\phi_i(T)+RT\ln p+RT\ln x_i,</span> <span class="tex-math">\phi_i</span> 为只依赖于温度的函数。保持温度和压强不变，通过某种方法把 CO<span class="tex-math">_2</span> 和空气分离出来。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求分离前后总体积的改变。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求分离前后熵改变量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求分离前后 Gibbs 自由能的改变量。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>判断这种分离是否可以自发实现。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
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
<p>1 摩尔 van der Waals 气体的状态方程为 <span class="tex-math tex-display">\Bigl(p+\frac{a}{V^2}\Bigr)(V-b)=RT</span> 其中 <span class="tex-math">p,V,T</span> 分别是压强、体积、温度，<span class="tex-math">a,b</span> 则是两个大于零的常数，<span class="tex-math">R</span> 为理想气体常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某理想 Carnot 热机此气体为工作物质，工作于 <span class="tex-math">T_1</span> 热源和 <span class="tex-math">T_2</span> 的冷源之间。请在 <span class="tex-math">p-V</span> 图上大体画出工作过程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>同上，在和 <span class="tex-math">T_1</span> 热源接触时，气体体积从 <span class="tex-math">V_1</span> 膨胀到 <span class="tex-math">V_2</span>，求这一过程吸热 <span class="tex-math">Q_1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求每经过一个循环的热机做功 <span class="tex-math">W</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 1、等温膨胀；2、绝热膨胀；3、等温压缩；4、绝热压缩。图略。</p>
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
<p>黑体辐射可以看成是处于平衡态下的光子气体。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>从电动力学可以得到黑体辐射能量 <span class="tex-math">U(T,V)=u(T)V</span>，并且压强 <span class="tex-math">p=u(T)/3</span>。其中 <span class="tex-math">T</span> 为温度，<span class="tex-math">u(T)</span> 为能量密度，只和温度有关。利用热力学关系求 <span class="tex-math">u(T)</span> 的表达式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从统计力学可以推导处平衡态下平均光子数目为 <span class="tex-math">N=bVT^3</span>，其中 <span class="tex-math">b</span> 为常数。根据某些模型宇宙大爆炸 380000 年后，宇宙温度降低到 <span class="tex-math">3000K</span> 以下。在此温度以下光子和物质脱耦合，宇宙的背景光子数基本保持不变。请证明这等价于光子气的熵保持不变，因此对于背景辐射来说，在这之后的宇宙膨胀可以等价于绝热膨胀。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>目前宇宙背景辐射温度大约为 3 K，估计从大爆炸 380000 年后到现在宇宙体积膨胀几倍？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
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
<p>考虑非简谐效应后，温度为 <span class="tex-math">T</span> 时一摩尔晶体的压强可近似为 <span class="tex-math tex-display">p(T,V)=f(V)+T\,g(V),</span> 其中 <span class="tex-math">f(V)</span> 和 <span class="tex-math">g(V)</span> 为两个只依赖于体积 <span class="tex-math">V</span> 的函数。假设晶体的等容热容服从 Dulong-Pettit 定律，<span class="tex-math">C_V\equiv 3R</span>，<span class="tex-math">R</span> 为理想气体常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>把 <span class="tex-math">g(V)</span> 用可观测量，例如热容、等压膨胀系数 <span class="tex-math">\beta=\frac{1}{V}\bigl(\frac{\partial V}{\partial T}\bigr)_p</span> 和等温压缩系数 <span class="tex-math">\kappa_T=-\frac{1}{V}\bigl(\frac{\partial V}{\partial p}\bigr)_T</span> 等，表示出来。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以温度和体积为自变量，写出晶体的内能 <span class="tex-math">U(T,V)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>体积、压强和温度分别从为 <span class="tex-math">V</span>、<span class="tex-math">p</span> 和 <span class="tex-math">T</span> 的晶体受到剧烈冲击后体积变为 <span class="tex-math">V_s</span>，并且受冲击后内能 <span class="tex-math">U_s</span> 相对于冲击前的内能 <span class="tex-math">U</span> 的改变量满足如下 Hugoniot 条件 <span class="tex-math tex-display">U_s-U=\frac{1}{2}(V_s-V)(p_s+p)\text{。}</span> 请用 <span class="tex-math">V,p,T</span> 和 <span class="tex-math">V_s</span> 表示出受冲击后的压强 <span class="tex-math">p_s</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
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
<p>水具有很多和其它物质不同的性质。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个大气压附近水的密度为 <span class="tex-math">\rho_W</span>，冰的密度为 <span class="tex-math">\rho_I</span>，冰融化为水的潜热为 <span class="tex-math">L</span>，求压强从 <span class="tex-math">p</span> 变成 <span class="tex-math">p+\Delta p</span> 后，水的熔点分别改变多少？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一般的液体凝固后密度变大，这会导致温度略低于熔点时，全部液体都会凝固变为固体。请解释这个现象。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由于冰的密度低于水的密度，这样地球表面的温度略低于冰的熔点时，达到热力学平衡后，水并不会全部变成冰。请解释这种现象。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知重力加速度为 <span class="tex-math">g</span>，计算温度降低 <span class="tex-math">\Delta T</span> 后浮在水面上冰的厚度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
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
