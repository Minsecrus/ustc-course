---
title: "2023 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2023 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2023-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（130 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>Stirling 热机使用回热器（regenerator）临时存放热，其工作循环包括如下四个过程。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>等温膨胀：气体和温度为 <span class="tex-math">T_1</span> 的高温热源接触，体积从 <span class="tex-math">V_1</span> 膨胀到 <span class="tex-math">V_2</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等容降温：保持体积 <span class="tex-math">V_2</span> 不变，气体向回热器释放热量 <span class="tex-math">Q_r</span> 温度降低到 <span class="tex-math">T_2</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等温压缩：气体和温度为 <span class="tex-math">T_2</span> 的低温热源接触，体积从 <span class="tex-math">V_2</span> 压缩到 <span class="tex-math">V_1</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等容升温：保持体积 <span class="tex-math">V</span> 不变，从回热器回收热，温度升高到 <span class="tex-math">T_1</span>。</p>
</dd>
</dl>
<p>以 N 摩尔理想气体为工作物质，其热容 <span class="tex-math">C_V</span> 是不依赖于温度的常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求每个过程系统对外做功和吸热大小。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算理想的 Stirling 热机的效率。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如果回热器的效率是 <span class="tex-math">\eta_R</span>，即每个循环系统从回热器回收热量最大值为 <span class="tex-math">\eta_RQ_r</span>，剩余部分需要从高温热源吸热来补充，求这种热机的效率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 每个过程做功 <span class="tex-math">\Delta W</span> 和吸热 <span class="tex-math">\Delta Q</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>等温膨胀 <span class="tex-math tex-display">\Delta Q_1=\Delta W_1=\int_{V_1}^{V_2}pdV=\int\frac{NRT_1}{V}dV=NRT_1\ln\frac{V_2}{V_1}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等容降温 <span class="tex-math tex-display">\begin{align*}
\Delta W_2&amp;=0\\
\Delta Q_2&amp;=\int_{T_1}^{T_2}C_VdT=C_V(T_2-T_1)\\
Q_r&amp;=-\Delta Q_2=C_V(T_1-T_2)
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等温压缩 <span class="tex-math tex-display">\Delta W_3=\Delta Q_3=\int_{V_2}^{V_1}pdV=\int_{V_2}^{V_1}\frac{NRT_2}{V}=NRT_2\ln\frac{V_1}{V_2}=-NRT_2\ln\frac{V_2}{V_1}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等容升温 <span class="tex-math tex-display">\begin{align*}
\Delta W_4&amp;=0\\
\Delta Q_4&amp;=\int_{T_2}^{T_1}C_VdT=C_V(T_1-T_2)
\end{align*}</span></p>
</dd>
</dl>
<p>2. 理想 Stirling 热机效率 <span class="tex-math tex-display">\begin{align*}
\Delta Q&amp;=\Delta Q_1=NRT_1\ln\frac{V_2}{V_1}\\
\Delta W&amp;=\Delta W_1+\Delta W_2+\Delta W_3+\Delta W_4=NR(T_1-T_2)\ln\frac{V_2}{V_1}\\
\eta&amp;=\frac{\Delta W}{\Delta Q}=\frac{T_1-T_2}{T_1}=1-\frac{T_2}{T_1}
\end{align*}</span></p>
<p>3. 回热器效率为 <span class="tex-math">\eta_R</span>，则 <span class="tex-math tex-display">\begin{align*}
\Delta Q&amp;=\Delta Q_1+Q_r-\eta_RQ_r=NRT_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)\\
\Delta W&amp;=NR(T_1-T_2)\ln\frac{V_2}{V_1}\\
\eta&amp;=\frac{\Delta W}{\Delta Q}=\frac{(T_1-T_2)\ln\frac{V_2}{V_1}}{T_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)}
\end{align*}</span> 注（助教评分稿的更正）：上式分子、分母中均应补上因子 <span class="tex-math">NR</span>，即 <span class="tex-math tex-display">\eta=\frac{NR(T_1-T_2)\ln\frac{V_2}{V_1}}{NRT_1\ln\frac{V_2}{V_1}+(1-\eta_R)C_V(T_1-T_2)}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>在面积为 A、距离为 <span class="tex-math">a</span> 的平行金属板之间有温度为 <span class="tex-math">T</span> 的热辐射，金属板的尺寸远大于二者的距离（<span class="tex-math">\sqrt{A}\gg a</span>）。在考虑 Casimir 效应（即零点振动的影响）后，辐射对于金属板的压强 <span class="tex-math">p_1</span> 和对侧面的压强 <span class="tex-math">p_2</span> 不同。热辐射的内能密度 <span class="tex-math">u=U/(Aa)</span> 以及压强在经典极限（<span class="tex-math">k_BT\gg 2\pi\hbar c/a</span>）下的表达式为 <span class="tex-math tex-display">u=\frac{\pi^2(k_BT)^4}{15(\hbar c)^3},\qquad p_1=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3},\qquad p_2=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\text{；}</span> 在量子极限下（<span class="tex-math">k_BT\ll 2\pi\hbar c/a</span>）相应的表达式为 <span class="tex-math tex-display">u=\frac{\zeta_3(k_BT)^3}{\pi(\hbar c)^2a}-\frac{\pi^2\hbar c}{720a^4},\qquad p_1=-\frac{\pi^2\hbar c}{240a^4},\qquad p_2=\frac{\zeta_3(k_BT)^3}{2\pi(\hbar c)^2a}+\frac{\pi^2\hbar c}{720a^4}\text{。}</span> 式中 <span class="tex-math">k_B</span>，<span class="tex-math">\hbar</span> 和 <span class="tex-math">c</span> 分别是 Boltzmann，Planck 常数和光速，<span class="tex-math">\zeta_3=\sum_{n=1}^\infty n^{-3}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明系统对外做功的元功表达式为 <span class="tex-math">dW=p_1Ada+p_2adA</span>。【提示：为简便计算，可以假设金属板为圆形或者正方形。】</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在经典极限下，计算 Gibbs 函数 <span class="tex-math">G_1(T,p_1,A)=U-TS+p_1Aa</span> 和 <span class="tex-math">G_2(T,a,p_2)=U-TS+p_2Aa</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分别求在经典、量子极限下的等容热容 <span class="tex-math">C_{A,a}(T)</span>。比较二者的不同之处，猜测导致这种不同的来源。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求在量子极限下 Casimir 熵 <span class="tex-math">S=S(U,A,a)</span> 的表达式。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （评分参考：分值分布 3/6/5/6。）</p>
<p>1. 假设金属板为半径为 <span class="tex-math">R</span> 的圆板，<span class="tex-math">A=\pi R^2</span>，作用在金属板上的力为 <span class="tex-math">F_1=p_1A</span>、方向垂直于金属板；作用在侧面的力为 <span class="tex-math">F_2=p_2\times 2\pi Ra</span>，方向平行于半径方向。当 <span class="tex-math">a\Rightarrow a+da</span>，半径 <span class="tex-math">R\Rightarrow R+dR</span> 时，系统对外做功 <span class="tex-math tex-display">\begin{align*}
dW&amp;=F_1da+F_2dR=p_1Ada+2\pi p_2aRdR\\
&amp;=p_1Ada+p_2ad(\pi R^2)=p_1Ada+p2adA
\end{align*}</span> 助教评分稿解法（两板各移动 <span class="tex-math">a/2</span>；括号内为得分点）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2023-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>正方形板： <span class="tex-math tex-display">\begin{align*}
dW&amp;=(2Ap_1)\Bigl(d\frac a2\Bigr)+(4\sqrt{A}ap_2)\Bigl(d\frac{\sqrt A}{2}\Bigr)\qquad\text{（1 分）}\\
&amp;=p_1Ada+2\sqrt{A}ap_2\frac{dA}{2\sqrt A}\\
&amp;=p_1Ada+p_2adA\qquad\text{（2 分）}
\end{align*}</span> 圆形板： <span class="tex-math tex-display">\begin{align*}
dW&amp;=(2Ap_1)\Bigl(d\frac a2\Bigr)+\Bigl(2\pi\sqrt{\frac A\pi}\,ap_2\Bigr)d\Bigl(\sqrt{\frac A\pi}\Bigr)\qquad\text{（1 分）}\\
&amp;=p_1Ada+p_2adA\qquad\text{（2 分）}
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
\Bigl(\frac{\partial S}{\partial T}\Bigr)_{Aa}&amp;=\frac1T\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^2}{15(\hbar c)^3}Aa\\
\Bigl(\frac{\partial S}{\partial a}\Bigr)_{TA}&amp;=\Bigl(\frac{\partial(p_1A)}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}A-\frac{\zeta_3k_B}{4\pi a^3}A\\
\Bigl(\frac{\partial S}{\partial A}\Bigr)_{Ta}&amp;=\Bigl(\frac{\partial(p_2a)}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}a+\frac{\zeta_3k_B}{8\pi a^2}\\
S&amp;=\frac{4\pi^2k_B^4T^3}{45(\hbar c)^3}Aa+\frac{\zeta_3k_B}{8\pi a^2}A\\
F&amp;=U-TS=-\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}Aa-\frac{\zeta_3k_BT}{8\pi a^2}A\\
G_1&amp;=F+p_1Aa=-\frac{\zeta_3k_BT}{8\pi a^2}A-\frac{\zeta_3k_BT}{4\pi a^2}A\\
&amp;=-\frac{3\zeta_3k_BT}{8\pi a^2}\\
G_2&amp;=F+p_2Aa=0
\end{align*}</span> （评分参考，据助教评分稿：<span class="tex-math">(\partial S/\partial T)_{Aa}</span>、<span class="tex-math">(\partial S/\partial a)_{TA}</span>、<span class="tex-math">(\partial S/\partial A)_{Ta}</span>、<span class="tex-math">S</span>、<span class="tex-math">G_1</span>、<span class="tex-math">G_2</span> 各 1 分。）</p>
<p>另解（助教评分稿，括号内为得分点）： <span class="tex-math tex-display">\begin{align*}
TdS&amp;=dU+p_1Ada+p_2adA\\
&amp;=d\Bigl(\frac{\pi^2(k_BT)^4}{15(\hbar c)^3}Aa\Bigr)+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3}\Bigr)Ada\\
&amp;\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\Bigr)adA\qquad\text{（1 分）}\\
&amp;=\frac{4\pi^2}{15}\frac{k_B^4T^3}{(\hbar c)^3}Aa\,dT+\frac{\pi^2}{15}\frac{(k_BT)^4}{(\hbar c)^3}Ada+\frac{\pi^2}{15}\frac{(k_BT)^4}{(\hbar c)^3}adA\\
&amp;\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3}\Bigr)Ada\\
&amp;\quad+\Bigl(\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\Bigr)adA\qquad\text{（2 分）}
\end{align*}</span> <span class="tex-math">\Rightarrow dS\quad\Rightarrow S</span>（1 分）<span class="tex-math">\quad\Rightarrow G_1</span>（1 分），<span class="tex-math">G_2</span>（1 分）。</p>
<p>3. 经典极限 <span class="tex-math tex-display">C_{Aa}=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{4\pi^2k_B^4T^3}{15(\hbar c)^3}Aa</span> 量子极限 <span class="tex-math tex-display">C_{Aa}=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T^2}{\pi(\hbar c)^2}A</span> 经典情况下热容和温度立方以及总体积 <span class="tex-math">V=Aa</span> 成正比，量子极限下和温度平方以及面积成正比。差比来源与在量子极限，垂直于金属板方向的辐射被冻结，体系从三维变成二维。</p>
<p>4. <span class="tex-math tex-display">\begin{align*}
T&amp;=\frac{1}{k_B}\Bigl(\frac{\pi(\hbar c)^2}{\zeta_3}\Bigr)^{1/3}\Bigl(\frac{U}{A}+\frac{\pi^2\hbar^2c}{720k_Ba^3}\Bigr)^{1/3}\\
\Bigl(\frac{\partial S}{\partial T}\Bigr)_{Aa}&amp;=\frac1T\Bigl(\frac{\partial U}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T}{\pi(\hbar c)^2}A\\
\Bigl(\frac{\partial S}{\partial a}\Bigr)_{TA}&amp;=\Bigl(\frac{\partial(p_1A)}{\partial T}\Bigr)_{Aa}=0\\
\Bigl(\frac{\partial S}{\partial A}\Bigr)_{Ta}&amp;=\Bigl(\frac{\partial(p_2a)}{\partial T}\Bigr)_{Aa}=\frac{3\zeta_3k_B^3T^2}{2\pi(\hbar c)^2}\\
S&amp;=\frac{3\zeta_3k_B^3T^2}{2\pi(\hbar c)^2}A\\
&amp;=\frac32k_BA\Bigl(\frac{\zeta_3}{\pi(\hbar c)^2}\Bigr)^{1/3}\Bigl(\frac{U}{A}+\frac{\pi^2\hbar^2c}{720k_Ba^3}\Bigr)^{2/3}
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>磁系统的元功（系统对外做功）为 <span class="tex-math">dW=-HdM</span>，<span class="tex-math">H</span> 为磁场，<span class="tex-math">M</span> 为磁矩。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明在稳定的磁系统中，<span class="tex-math">C_M\ge 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在临界点（<span class="tex-math">T=T_c</span>，<span class="tex-math">H=0</span>），系统的热力学量具有奇异性，<span class="tex-math">\chi_T(T,H=0)=\bigl(\frac{\partial M}{\partial H}\bigr)_T=C|T-T_c|^{-\gamma}</span>，<span class="tex-math">M(T,H=0)=M_0|T-T_c|^{\beta}</span>，其中 <span class="tex-math">C</span> 和 <span class="tex-math">D</span> 为常数，<span class="tex-math">\beta</span> 和 <span class="tex-math">\gamma</span> 为临界指数，求 <span class="tex-math">T\simeq T_c</span>，<span class="tex-math">H=0</span> 时 <span class="tex-math">C_H-C_M</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在临界点附近，<span class="tex-math">C_H(T,H=0)=A|T-T_c|^{-\alpha}</span>，<span class="tex-math">A</span> 为常数，<span class="tex-math">\alpha</span> 是另一个临界指数。假设这些临界指数均大于零，利用系统的稳定条件，证明 Rushbrook 关系：<span class="tex-math">\alpha+2\beta+\gamma\ge 2</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （评分参考：分值分布 10/5/5。）</p>
<p>1. 孤立系统中，总能量保持 <span class="tex-math">2U</span>，总磁矩保持 <span class="tex-math">2M</span>，达到平衡时熵 <span class="tex-math">S_T</span> 极大。由此可以得到体系中所有位置温度相同。把系统均匀分成两个部分，每部分内能都是 <span class="tex-math">U</span>，磁矩为 <span class="tex-math">M</span>，熵为 <span class="tex-math">S=S(U,M)</span>， <span class="tex-math tex-display">\begin{align*}
dS&amp;=\frac1TdU+\frac HTdM\\
S_T&amp;=S(U,M)+S(U,M)=2S(U,M)
\end{align*}</span> 第一部分内能变为 <span class="tex-math">U+\delta U</span>，第二部分内能变为 <span class="tex-math">U-\delta U</span>，总熵改变量为 <span class="tex-math tex-display">\begin{align*}
0\ge\delta S_T&amp;=S(U+\delta U,M)+S(U-\delta U,M)-2S(U,M)\\
&amp;=\frac{\partial^2S}{\partial U^2}\delta U^2=\Bigl(\frac{\partial 1/T}{\partial U}\Bigr)_M\Delta U^2=-\frac{1}{T^2}\Bigl(\frac{\partial T}{\partial U}\Bigr)_M\Delta U^2\\
&amp;=-\frac{1}{T^2C_M}\Delta U^2\\
C_M&amp;\ge 0
\end{align*}</span> 另解（助教评分稿，括号内为累计得分）： <span class="tex-math tex-display">\begin{align*}
dU&amp;=TdS+HdM\\
dS&amp;=\frac1TdU-\frac HTdM\qquad\text{（2 分）}
\end{align*}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2023-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>在系统内划分出一子系统；则 <span class="tex-math">S=S_1+S_2</span> 且 <span class="tex-math">S_1\gg S_2</span>。考虑该系为孤立系统，则由熵判据，稳定平衡时： <span class="tex-math tex-display">\Delta S=\Delta S_1+\Delta S_2&lt;0\qquad\text{（熵取极大，虚变动使 $S$ 减小）}\qquad\text{（4 分）}</span> <span class="tex-math tex-display">\Delta S=\delta S+\frac12\delta^2S+\cdots\cdots</span> 平衡时 <span class="tex-math">\delta S=0</span>；现考察 <span class="tex-math">\delta^2S</span>。（6 分） <span class="tex-math tex-display">\begin{gather*}
\delta^2S=\delta^2S_1+\delta^2S_2\simeq\delta^2S_1\qquad\text{（因所有 $\delta^2S_1$ 中的 $S_1(U,V)$ 的 2 阶导都反比于物质的量）}\\
\delta^2S=\Bigl(\frac{\partial^2S}{\partial U^2}\Bigr)_M(\delta U)^2+2\Bigl(\frac{\partial^2S}{\partial U\partial M}\Bigr)\delta U\delta M+\Bigl(\frac{\partial^2S}{\partial M^2}\Bigr)_U(\delta M)^2&lt;0
\end{gather*}</span> 则 <span class="tex-math">\bigl(\frac{\partial^2S}{\partial U^2}\bigr)_M&lt;0</span> 为 <span class="tex-math">\delta^2S&lt;0</span> 的必要不充分条件。（8 分） <span class="tex-math tex-display">\frac{\partial^2S}{\partial U^2}=\frac{\partial}{\partial U}\Bigl(\frac1T\Bigr)_M=-\frac{1}{T^2}\Bigl(\frac{\partial T}{\partial U}\Bigr)_M=-\frac{1}{T^2C_M}&lt;0</span> <span class="tex-math tex-display">C_M&gt;0\qquad\text{（10 分）}</span> 若使用 <span class="tex-math">F</span>、<span class="tex-math">G</span>，则要特别注意，若将 <span class="tex-math">F</span>、<span class="tex-math">G</span> 展开为 <span class="tex-math">\delta T</span> 的级数则是错误的！！无法证明结论，原因是 <span class="tex-math">T</span> 作为强度量无法用于判断平衡是否稳定！！！<span class="tex-math">\Delta F(U,V)&gt;0</span>，<span class="tex-math">\Delta G(U,V)&gt;0</span> 则是可以的。</p>
<p>2. <span class="tex-math tex-display">\begin{align*}
dF&amp;=-SdT+HdM\\
C_H&amp;=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_H=T\frac{\partial(S,H)}{\partial(T,H)}=T\frac{\partial(S,H)}{\partial(T,M)}\frac{\partial(T,M)}{\partial(T,H)}\\
&amp;=T\Bigl[\Bigl(\frac{\partial S}{\partial T}\Bigr)_M\Bigl(\frac{\partial H}{\partial M}\Bigr)_T-\Bigl(\frac{\partial S}{\partial M}\Bigr)_T\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigr]\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
&amp;=C_M+T\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigl(\frac{\partial H}{\partial T}\Bigr)_M\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
&amp;=C_M+T\frac{\partial(H,M)}{\partial(T,M)}\frac{\partial(H,M)}{\partial(T,M)}\frac{\partial(M,T)}{\partial(H,T)}\\
&amp;=C_M+T\frac{\partial(H,T)}{\partial(T,M)}\frac{\partial(H,M)}{\partial(H,T)}\Bigl[-\frac{\partial(H,M)}{\partial(H,T)}\Bigr]\\
&amp;=C_M+T\Bigl[\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]^2/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
C_H-C_M&amp;=T\Bigl[\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]^2/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\simeq\frac{4T_cM_0^2}{C}|T-T_c|^{2\beta-2+\gamma}
\end{align*}</span> 注：助教评分稿中此小问的结果写作 <span class="tex-math">C_H=C_M+\dfrac{M_0^2\beta^2}{C}T_c|T-T_c|^{2\beta-2+\gamma}</span>（5 分）。</p>
<p>3. 由稳定性条件 <span class="tex-math">C_H\ge C_H-C_M</span>，以及临界点附近热容行为 <span class="tex-math tex-display">\begin{align*}
A|T-T_c|^{-\alpha}&amp;\ge\frac{4T_cM_0^2}{C}|T-T_c|^{2\beta+\gamma-2}\\
-\alpha&amp;\le 2\beta+\gamma-2\\
2&amp;\le\alpha+2\beta+\gamma
\end{align*}</span> （评分参考，据助教评分稿：写出 <span class="tex-math">C_H&gt;C_H-C_M</span> 累计 3 分，推出 <span class="tex-math">\alpha+2\beta+\gamma\ge 2</span> 累计 5 分。）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>考虑潮湿空气在大气层中上升的问题。地面上有一团空气，其温度 <span class="tex-math">T_0=300</span> K，压强 <span class="tex-math">p_0</span> 为一个大气压，水蒸汽的摩尔百分比为 <span class="tex-math">x</span>。把此气体当成是理想气体，其摩尔质量为 <span class="tex-math">m</span>，等压热容和等容热容的比值为 <span class="tex-math">\gamma=5/3</span>。在同等条件下，潮湿空气的密度低于干燥空气，因此潮湿空气会上升。假设气体上升过程是绝热的，且不考虑水蒸汽凝结成水，求此气体的压强和温度随高度的变化。（15 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;[p(z)-p(z+\Delta z)]A=Nmg\Rightarrow\frac{dp}{dz}A\Delta z=Nmg\\
&amp;\frac{dp}{dz}=-\frac{N}{A\Delta z}mg=-\frac{p}{RT}mg\Rightarrow\frac{dp}{p}=-\frac{mg}{RT}dz\\
&amp;const\equiv pV^\gamma=CpT/p^\gamma\Rightarrow p^{1-\gamma}T^\gamma\equiv const\\
&amp;(1-\gamma)p^{-\gamma}T^\gamma dp+\gamma p^{1-\gamma}T^{\gamma-1}dT=0\\
&amp;(\gamma-1)\frac{dp}{p}=\gamma\frac{dT}{T}\Rightarrow\frac{mg}{RT}dz=\frac{\gamma}{\gamma-1}\frac{dT}{T}\\
&amp;dT=-\frac{(\gamma-1)mg}{\gamma R}dz\Rightarrow T(z)=T_0-\frac{(\gamma-1)mg}{\gamma R}z\\
&amp;\frac{dp}{p}=-\frac{mg}{T_0-(1-\gamma^{-1})mgz/R}dz\\
&amp;\ln\frac{p}{p_0}=\ln\frac{mg/[T_0-(1-\gamma^{-1})mgz/R]}{mg/T_0}=-\ln\Bigl[1-(1-\gamma^{-1})mgz/(RT_0)\Bigr]
\end{align*}</span> 评分参考（助教评分稿，括号内为各步得分；注：<span class="tex-math">\gamma=\frac53</span>，<span class="tex-math">1-\frac1\gamma=\frac25</span>，<span class="tex-math">\frac{\gamma}{\gamma-1}=\frac52</span>）：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">dp=-dn\,mg</span>（2 分）</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">dn=\dfrac{p}{RT}dz</span>（2 分）</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\Rightarrow\dfrac{dp}{p}=-\dfrac{mg}{RT}dz</span>（2 分）</p>
</dd>
<dt><span>④</span></dt>
<dd>
<p>绝热 <span class="tex-math">pV^\gamma=\mathrm{Const}\Rightarrow p^{1-\gamma}T^\gamma=\mathrm{Const}</span>（3 分）</p>
</dd>
<dt><span>⑤</span></dt>
<dd>
<p><span class="tex-math">\Rightarrow(\gamma-1)\dfrac{dp}{p}=\gamma\dfrac{dT}{T}</span>（3 分）</p>
</dd>
<dt><span>⑥</span></dt>
<dd>
<p><span class="tex-math">\Rightarrow dT=-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{R}dz</span>（2 分）</p>
</dd>
<dt><span>⑦</span></dt>
<dd>
<p><span class="tex-math">\Rightarrow T(z)=T_0-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{R}z</span>（3 分）</p>
</dd>
<dt><span>⑧</span></dt>
<dd>
<p><span class="tex-math">\Rightarrow p(z)=p_0\Bigl(\dfrac{T(z)}{T_0}\Bigr)^{\frac{\gamma}{\gamma-1}}=p_0\Bigl(1-\Bigl(1-\dfrac1\gamma\Bigr)\dfrac{mg}{RT_0}z\Bigr)^{\frac{\gamma}{\gamma-1}}</span>（3 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>温度为 <span class="tex-math">100^\circ</span>C 时，水的饱和蒸汽压为一个大气压。水变为蒸汽的潜热 <span class="tex-math">L=4\times10^4\,\mathrm{J/mol}</span>，<span class="tex-math">L</span> 随温度变化可以忽略。假设水蒸汽为理想气体，并且水的摩尔体积远远小于水蒸汽的摩尔体积。（25 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时水的饱和蒸汽压为 <span class="tex-math">p^*(T)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>把空气当成理想混合气体，在温度为 <span class="tex-math">T</span>，压强为 <span class="tex-math">p</span> 时，空气中水蒸汽的化学势为 <span class="tex-math">\mu_v(T,p,x)=\mu_v^0(T,p)+RT\ln x</span>，其中 <span class="tex-math">x</span> 是空气中水蒸汽的摩尔百分比。求能够凝结成水的压强和温度的关系。【提示：因为水摩尔体积很小，水的化学势 <span class="tex-math">\mu_w(T,p)\simeq\mu_w(T,p^*(T))</span>。】</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用第四题的结果，求绝热上升的潮湿空气中水蒸汽凝结为雨的高度。可以只列出方程，不求解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>同上一小题，有部分水蒸汽凝结为雨掉落后。如果这团空气下降到地面出，那么其温度会高于初始的温度 <span class="tex-math">T_0</span>。请解释这一现象。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
&amp;\mu_v(T,p^*)=\mu_w(T,p^*)\\
&amp;-s_vdT+v_vdp^*=-s_w+v_wdp^*\Rightarrow\frac{dp^*}{dT}=\frac{s_v-s_w}{v_v-v_w}=\frac{T(s_v-s_w)}{T(v_v-v_w)}=\frac{L}{T(v_v-v_w)}\\
&amp;v_v=\frac{RT}{p}\qquad v_w\simeq 0\\
&amp;\frac{dp^*}{dT}=\frac{Lp^*}{RT^2}\Rightarrow\ln\frac{p^*(T)}{p^*(T_v)}=\frac{L}{RT_v}-\frac{L}{RT}\\
&amp;p^*(T)=p^*(T_v)e^{\frac{L}{RT_v}-\frac{L}{RT}}\\
&amp;T_v=100^\circ C=373K,\ p_V^*=p_0=1atm
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
&amp;\mu_v(T,p,x)=\mu_v(T,p)+RT\ln x\\
&amp;\mu_v(T,p_x^*,x)=\mu_v(T,p_x^*)+RT\ln x=\mu_w(T,p_x^*)=\mu_w(T,p^*)=\mu_v(T,p^*)\\
&amp;xp_x^*(T)=p^*(T)\Rightarrow p_x^*(T)=p^*(T)/x
\end{align*}</span></p>
<p>3. 开始凝结出水时，满足 <span class="tex-math">p=p^*(T)/x</span>，以及 <span class="tex-math tex-display">\begin{align*}
\ln\frac{p}{p_0}&amp;=\frac{\gamma}{\gamma-1}\ln\Bigl(\frac{T}{T_0}\Bigr)&amp;T_0&amp;=300K\\
\ln\frac{p}{p_0}&amp;=\ln\frac{p^*(T)}{xp_0}=\frac{L}{RT_v}-\frac{L}{RT}-\ln x
\end{align*}</span> 连立求解这两个方程，得到 <span class="tex-math">T</span>，再利用 <span class="tex-math tex-display">z=\frac{RT\gamma(T_0-T)}{(\gamma-1)mg}</span> 得到高度 <span class="tex-math">z</span>。（助教评分稿中此式分子的 <span class="tex-math">T</span> 被涂去，即 <span class="tex-math">z=\dfrac{R\gamma(T_0-T)}{(\gamma-1)mg}</span>。）</p>
<p>4. 水蒸汽凝结成水之后释放热（潜热），温度升高。因此下降之后温度高于原始温度。</p>
<p>（评分参考，据助教评分稿批注：第 1 小问三段推导各 2 分，最后一段也可给出数值解；第 2 小问只写出（猜出）<span class="tex-math">p_x^*/p^*=x</span> 得 1 分，其余 5 分，平衡条件 2 分，批注推导为 <span class="tex-math">\mu_v(T,p_x^*)-\mu_v(T,p^*)=\int\frac{RT}{p}dp=RT\ln\frac{p_x^*}{p^*}</span>；第 3 小问 <span class="tex-math">\ln\frac{p}{p_0}=\frac{\gamma}{\gamma-1}\ln\bigl(\frac{T}{T_0}\bigr)</span> 得 1 分（由第四题结果，<span class="tex-math">p=p_0\bigl(1-\frac25\frac{mgz}{RT_0}\bigr)^{5/2}</span>，<span class="tex-math">T=T_0-\frac25\frac{mgz}{R}</span>），<span class="tex-math">z</span> 的表达式得 2 分，剩余 4 分（代入 <span class="tex-math">xp_x^*=p^*(T)</span> 关系）。）</p>
</dd>
</dl>
</div>
