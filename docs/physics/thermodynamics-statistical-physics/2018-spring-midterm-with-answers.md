---
title: "2018 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2018 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2018-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2018-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>有一体积为 <span class="tex-math">2V</span> 的容器，容器被一传热很慢并且可以自由移动的挡板分成左右两个部分。这两部分均有 <span class="tex-math">N</span> 摩尔理想气体，其温度分别保持在 <span class="tex-math">T_L</span> 和 <span class="tex-math">T_R</span> 不变。由于挡板传热很慢，两部分气体内部可以近似处于各自的平衡态。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求左右两部分气体的压强。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求左右两部分气体的密度（即气体摩尔数/占据体积）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>单位时间里通过挡板从左向右传到的热量为 <span class="tex-math">\kappa(T_L-T_R)</span>，求熵产生率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;pV_L = NRT_L \to V_L = NRT_L/p \qquad pV_R = NRT_R \to V_R = NRT_R/p\\
&amp;2V = V_L+V_R = NR(T_L+T_R)/p\\
&amp;p = NR(T_L+T_R)/(2V)\\
&amp;\rho_L = N/V_L = p/RT_L = \frac{N(T_L+T_R)}{2VT_L} \qquad \rho_R = \frac{N(T_L+T_R)}{2VT_R}\\
&amp;\dot S_e = \frac{-\dot Q_L}{T_L}+\frac{\dot Q_R}{T_R} = \kappa\Bigl(-\frac{T_L-T_R}{T_L}+\frac{T_L-T_R}{T_R}\Bigr)\\
&amp;\phantom{\dot S_e} = \kappa\Bigl(\frac{T_L}{T_R}+\frac{T_R}{T_L}-2\Bigr)
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>利用 Debye 模型，一固体的摩尔等容热容 <span class="tex-math">C_V(T,V)=C(\Theta_D/T)</span>，其中 Debye 温度 <span class="tex-math">\Theta_D=\Theta_D(V)</span> 只依赖于体积。在温度 <span class="tex-math">T\gg\Theta_D</span> 时，<span class="tex-math">C\simeq 3R</span>；<span class="tex-math">T\ll\Theta_D</span> 时，<span class="tex-math">C\simeq(12\pi^4R/5)(T/\Theta_D)^3</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用热力学第三定律，求一摩尔该固体的绝对熵 <span class="tex-math">S(T,V)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求该固体的等容压力系数 <span class="tex-math">\bigl(\frac{\partial p}{\partial T}\bigr)_V</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实验发现该固体的等温压缩系数 <span class="tex-math">\kappa_T=-\frac{1}{V}\bigl(\frac{\partial V}{\partial p}\bigr)_T</span> 和温度无关，求等压膨胀系数 <span class="tex-math">\alpha=\frac{1}{V}\bigl(\frac{\partial V}{\partial T}\bigr)_p</span> 对温度的依赖关系。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
S(T,V) &amp;= S(0,V)+\int_0^T\Bigl(\frac{\partial S}{\partial T}\Bigr)_V d\tau\\
&amp;= 0+\int_0^T\frac{C_v(\tau,V)}{\tau}d\tau\\
&amp;= \int_0^T\frac{C(\Theta_D/\tau)}{\tau}d\tau
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
\Bigl(\frac{\partial p}{\partial T}\Bigr)_V = \Bigl(\frac{\partial S}{\partial V}\Bigr)_T &amp;= \Bigl(\frac{\partial}{\partial V}\Bigr)_T\int_0^T\frac{C(\Theta_D/\tau)}{\tau}d\tau\\
&amp;= \int_0^T\frac{C'(\Theta_D/\tau)}{\tau^2}\frac{d\Theta_D}{dV}d\tau\\
&amp;= -\frac{1}{\Theta_D}\frac{d\Theta_D}{dV}\int_0^T C'(\Theta_D/\tau)d(\Theta_D/\tau)\\
&amp;= -\frac{1}{\Theta_D}\frac{d\Theta_D}{dV}C(\Theta_D/T)\\
&amp;= -\frac{d\ln\Theta_D}{dV}C_V(T,V)
\end{align*}</span></p>
<p>3. <span class="tex-math tex-display">\begin{align*}
\alpha = \frac{1}{V}\Bigl(\frac{\partial V}{\partial T}\Bigr)_p &amp;= \frac{1}{V}\frac{\partial(V,p)}{\partial(T,p)} = \frac{1}{V}\frac{\partial(V,p)}{\partial(V,T)}\frac{\partial(V,T)}{\partial(T,p)}\\
&amp;= -\frac{1}{V}\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\Bigl(\frac{\partial V}{\partial p}\Bigr)_T = \kappa_T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\\
&amp;= -\frac{d\ln\Theta_D}{dV}\kappa_T C_V(T,V)
\end{align*}</span> 因为 <span class="tex-math">d\ln\Theta_D/dV</span> 和 <span class="tex-math">\kappa_T</span> 与温度无关，因此 <span class="tex-math">\alpha</span> 对温度的依赖关系和热容相同。即在高温时为常数，低温时和 <span class="tex-math">T^3</span> 成正比。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>在 10 到 500 mK 区间，<span class="tex-math">^3</span>He 有液态和固态两个相。由于自旋的贡献，一摩尔固态 <span class="tex-math">^3</span>He 在这个温度区间的熵近似为 <span class="tex-math">R\ln 2\simeq 0.69\,R</span>。液态 <span class="tex-math">^3</span>He 的摩尔等容热容和温度的关系为 <span class="tex-math">C_V=RT/T_0</span>，其中 <span class="tex-math">T_0\simeq 300</span> mK 与体积几乎无关。液态和固态 <span class="tex-math">^3</span>He 的摩尔体积分别是 <span class="tex-math">v^l</span> 和 <span class="tex-math">v^s</span>；二者可近似为常数，且 <span class="tex-math">v^l&gt;v^s</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>0 K 时，液态 <span class="tex-math">^3</span>He 的熵为零；求温度为 <span class="tex-math">T</span> 时液态 <span class="tex-math">^3</span>He 的摩尔熵。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请判断相同温度，压强大时哪个相更稳定，并说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请定性画出这个区间的相图，并说明理由。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
s_l &amp;= s_l(0,v_l)+\int_0^R\Bigl(\frac{\partial s}{\partial T}\Bigr)_V dT = 0+\int_0^R\frac{c_V}{T}dT\\
&amp;= RT/T_0
\end{align*}</span></p>
<p>2. 从稳定性条件，压强增大时体积减小。所以固体相更加稳定。</p>
<p>3. <span class="tex-math tex-display">\frac{dp}{dT}=\frac{s_s-s_l}{v_s-v_l}</span></p>
<div class="minipage">
<p>由于 <span class="tex-math">v_s-v_l&lt;0</span>，低温下 <span class="tex-math">T&lt;T_0\ln 2\simeq 200</span> mK 时，固态摩尔熵大于液态摩尔熵，因此共存线斜率小于零；高温 <span class="tex-math">T&gt;T_0\ln 2\simeq 200</span> mK 时，液态摩尔熵大于固态摩尔熵，共存线斜率大于零。又因为，高压下固态更稳定，因此相图如图。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2018-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>在有外电场时，某气体的压强可以表示为 <span class="tex-math">p=RT\rho+\sum_{n&gt;1}B_n\rho^n</span>，其中 <span class="tex-math">\rho=N/V</span> 是密度，<span class="tex-math">R</span>，<span class="tex-math">N</span> 和 <span class="tex-math">V</span> 分别是理想气体常数，气体的摩尔数和体积。<span class="tex-math">n</span> 阶维理系数 <span class="tex-math">B_n=B_n(T,E)</span> 依赖于温度 <span class="tex-math">T</span> 和外电场 <span class="tex-math">E</span>。【提示：总电偶极矩 <span class="tex-math">\mathcal{P}_d</span> 改变时，系统对外做功的元功表达式为 <span class="tex-math">\text{đ}W=-Ed\mathcal{P}_d</span>。】</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出该系统可逆元过程内能改变量的完整表达式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请证明单位体积的电偶极矩 <span class="tex-math">P_d=\mathcal{P}_d/V</span> 只依赖于温度 <span class="tex-math">T</span>，密度 <span class="tex-math">\rho</span> 以及电场 <span class="tex-math">E</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在该气体密度趋于零时，总电偶极矩为 <span class="tex-math">\mathcal{P}_{d0}=NP_{d0}</span>，其中 <span class="tex-math">P_{d0}=P_{d0}(T,E)</span> 只依赖于温度和电场。求状态方程 <span class="tex-math">P_d(T,\rho,E)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求该气体的电致伸缩系数 <span class="tex-math">\frac{1}{V}\bigl(\frac{\partial V}{\partial E}\bigr)_{T,p}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
dU = TdS-pdV+Ed\mathcal{P}_d\\
d\tilde F = -SdT-pdV-\mathcal{P}_d dE\\
\Bigl(\frac{\partial\mathcal{P}_d}{\partial V}\Bigr)_{N,T,E} = \Bigl(\frac{\partial p}{\partial E}\Bigr)_{N,T,V} = \sum_{n&gt;1}\partial_E B_n\rho^n = \sum_{n&gt;1}\frac{N^n\partial_E B_n}{V^n}\\
\int_\infty^V\Bigl(\frac{\partial\mathcal{P}_d}{\partial V}\Bigr)_{N,T,E}dV = \int_\infty^V\Bigl[\sum_{n&gt;1}\frac{N^n\partial_E B_n}{V^n}\Bigr]dV\\
\mathcal{P}_d-\mathcal{P}_{d0} = -\sum_{n&gt;1}\frac{N^n(\partial_E B_n)}{(n-1)V^{n-1}}\\
\mathcal{P}_d = NP_{d0}-V\sum_{n&gt;1}\frac{(\partial_E B_n)}{n-1}\rho^n\\
P_d(T,E,\rho) = \frac{\mathcal{P}_d}{V} = P_{d0}\rho-\sum_{n&gt;1}\frac{(\partial_E B_n)}{n-1}\rho^n
\end{gather*}</span> <span class="tex-math tex-display">\begin{align*}
\Bigl(\frac{\partial p}{\partial V}\Bigr)_{N,T,E} &amp;= -\frac{NRT}{V^2}-\sum_{n&gt;1}\frac{nN^nB_n}{V^{n+1}} = -\frac{1}{V}\Bigl[RT\rho+\sum_{n&gt;1}nB_n\rho^n\Bigr]\\
\frac{1}{V}\Bigl(\frac{\partial V}{\partial E}\Bigr)_{N,T,p} &amp;= \frac{1}{V}\frac{\partial(V,p)}{\partial(E,p)} = \frac{1}{V}\frac{\partial(V,E)}{\partial(E,p)}\frac{\partial(V,p)}{\partial(V,E)}\\
&amp;= -\frac{1}{V}\Bigl(\frac{\partial p}{\partial E}\Bigr)_{T,V}\Bigl(\frac{\partial V}{\partial p}\Bigr)_{T,E} = \frac{-1}{V}\Bigl(\frac{\partial p}{\partial E}\Bigr)_{T,V}\Big/\Bigl(\frac{\partial p}{\partial V}\Bigr)_{T,E}\\
&amp;= \frac{\sum_{n&gt;1}(\partial_E B_n)\rho^n}{RT\rho+\sum_{n&gt;1}nB_n\rho^n}
\end{align*}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>黑洞是广义相对论预言的最奇特的天体，它的引力强大到逃逸速度超过光速。由于相对论效应，在经典物理里任何物质（包括电磁波）都无法脱离黑洞视界。因此，黑洞是“黑”的，我们无法直接“看”到它。但是 Hawking 发现，考虑量子效应后黑洞可以向外辐射电磁波。这种辐射可以等价为在黑洞视界上的黑体辐射。用如下模型考虑黑洞的 Hawking 辐射问题：黑洞的宏观性质由其质量 <span class="tex-math">M</span>，角动量 <span class="tex-math">J</span> 和电荷 <span class="tex-math">Q</span> 完全决定。黑洞热力学基本关系为 <span class="tex-math">dU=TdS+\Omega dJ+\Phi dQ</span>，其中 <span class="tex-math">\Omega</span> 为角速度，<span class="tex-math">\Phi</span> 为静电势。质量为 <span class="tex-math">M</span>、<span class="tex-math">J=0</span>、<span class="tex-math">Q=0</span> 的黑洞视界半径 <span class="tex-math">r=2GM/c^2</span>，内能 <span class="tex-math">U=Mc^2</span>，熵 <span class="tex-math">S=k_BAc^3/(4G\hbar)</span>，<span class="tex-math">A=4\pi r^2</span> 是黑洞视界的面积。其中 <span class="tex-math">c,\hbar,k_B</span> 和 <span class="tex-math">G</span> 分别是光速、约化 Planck 常数、Boltzmann 常数和重力常数；Stephen—Boltzmann 常数 <span class="tex-math">\sigma=\pi^2k_B^4/(60\hbar^3c^2)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出 <span class="tex-math">J=0</span>，<span class="tex-math">Q=0</span> 时的特性函数 <span class="tex-math">S(U,J,Q)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求质量为 <span class="tex-math">M</span> 的黑洞的温度 <span class="tex-math">T</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由于黑洞温度不为零，在其表面（即黑洞视界）有热辐射。黑洞的 Hawking 辐射可以等价为温度为 <span class="tex-math">T</span> 的理想黑体辐射，求 Hawking 辐射功率和黑洞质量 <span class="tex-math">M</span> 的关系。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>由于辐射，黑洞能量将减小。从质能关系 <span class="tex-math">U=Mc^2</span>，这意味着黑洞质量随时间降低。不考虑其它因素，求该黑洞因为辐射而消失所需要的时间。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;U = Mc^2\to M = U/c^2\\
&amp;r = 2GM/c^2 = 2GU/c^4\\
&amp;A = 4\pi r^2 = 4\pi(2GU/c^4)^2 = \frac{16\pi G^2U^2}{c^4}\\
&amp;S = k_BAc^3/(4G\hbar) = \frac{k_Bc^3}{4G\hbar}\frac{16\pi G^2U^2}{c^4}\\
&amp;\phantom{S} = \frac{4\pi k_BG}{\hbar c}U^2\\
&amp;\frac{1}{T} = \Bigl(\frac{\partial S}{\partial U}\Bigr)_{J,Q} = \frac{8\pi k_BG}{\hbar c}U = \frac{8\pi k_BG}{\hbar c^3}M
\end{align*}</span> 辐射功率 <span class="tex-math tex-display">\begin{align*}
P = A\sigma T^4 &amp;= \sigma 4\pi\Bigl(\frac{2GM}{c^2}\Bigr)^2\Bigl(\frac{\hbar c^3}{8\pi GMk_B}\Bigr)^4\\
&amp;= \frac{\pi^2k_B^4}{60\hbar^3c^2}\frac{16\pi G^2M^2}{c^4}\frac{\hbar^4c^{12}}{8^4\pi^2G^4k_B^4M^4}\\
&amp;= \frac{\hbar c^6}{15360\pi G^2M^2}\\
-\frac{d(Mc^2)}{dt} &amp;= P = \frac{\hbar c^6}{15360\pi G^2M^2}\\
\frac{dM}{dt} &amp;= -\frac{\hbar c^4}{15360\pi G^2M^2} = -\frac{K_{ev}}{M^2}\\
\int_{M_0}^0 M^2dM &amp;= -\int_0^{\tau_{ev}}K_{ev}dt\\
\tau_{ev} &amp;= \frac{M_0^3}{3K_{ev}} = \frac{5120\pi G^2}{\hbar c^4}M_0^3
\end{align*}</span></p>
</dd>
</dl>
</div>
