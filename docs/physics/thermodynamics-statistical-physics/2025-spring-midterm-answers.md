---
title: "2025 年春季学期热力学与统计物理（A）期中试卷参考解答"
---

# 2025 年春季学期热力学与统计物理（A）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2025-spring-midterm) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>把系统分为相同的两个部分，<span class="tex-math">U_1=U_2=U/2</span>，<span class="tex-math">S_1=S_2=S/2</span>，<span class="tex-math">L_1=L_2=L/2</span>，这两部分达到平衡时满足 <span class="tex-math tex-display">dU_i=TdS_i+fdL_i\qquad\qquad i=1,2</span> 由稳定性条件，保持 <span class="tex-math">S,L</span> 不变时，系统达到稳定平衡态，<span class="tex-math">U</span> 极小。假设 <span class="tex-math">S_1</span> 变为 <span class="tex-math">S_1+\Delta S</span>，<span class="tex-math">L_1</span> 变为 <span class="tex-math">L_1+\Delta L</span>，那么 <span class="tex-math">S_2,L_2</span> 相应变为 <span class="tex-math">S_2-\Delta S</span>，<span class="tex-math">L_2-\Delta S</span>（原文如此）。系统总能量改变为 <span class="tex-math tex-display">\begin{align*}
\Delta U&amp;=\frac12\Big[\frac{\partial^2U_1}{\partial S_1^2}+\frac{\partial^2U_2}{\partial S_2^2}\Big]\Delta S^2+\frac12\Big[\frac{\partial^2U_1}{\partial L_1^2}+\frac{\partial^2U_2}{\partial L_2^2}\Big]\Delta L^2\\
&amp;\quad+\Big[\frac{\partial^2U_1}{\partial S_1\partial L_1}+\frac{\partial^2U_2}{\partial S_2\partial L_2}\Big]\Delta L\Delta S\\
&amp;=\frac{\partial^2U}{\partial S^2}\Delta S^2+\frac{\partial^2U}{\partial L^2}\Delta L^2+2\frac{\partial^2U}{\partial L\partial S}\Delta L\Delta S
\end{align*}</span> 要求平衡时系统达到 <span class="tex-math">U</span> 极小，那么任何对平衡的偏离都会导致 <span class="tex-math">U</span> 变大，即 <span class="tex-math">\Delta U&gt;0</span>，因此 <span class="tex-math tex-display">\begin{gather*}
0&lt;\frac{\partial^2U}{\partial S^2}=\Big(\frac{\partial T}{\partial S}\Big)_L\\
0&lt;\frac{\partial^2U}{\partial L^2}=\Big(\frac{\partial f}{\partial L}\Big)_S
\end{gather*}</span> 同理，保持温度和总长度 <span class="tex-math">L</span> 不变时，系统稳定平衡时 <span class="tex-math">F</span> 极小。同样把系分为两个相同的部分，<span class="tex-math">L_1=L_2=L/2</span>。做改变 <span class="tex-math">L_1\Rightarrow L_1+\Delta L</span>，<span class="tex-math">L_2=L_2-\Delta L</span>，自由能变动为 <span class="tex-math tex-display">\begin{gather*}
dF=-SdT+fdL\\
\Delta F=\frac{\partial^2F}{\partial L^2}\Delta L^2&gt;0
\end{gather*}</span> 因此 <span class="tex-math tex-display">\frac{\partial^2F}{\partial L^2}=\Big(\frac{\partial f}{\partial L}\Big)_T&gt;0</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
dU=TdS+fdL\qquad&amp;\Rightarrow dF=-SdT+fdL\\
\Big(\frac{\partial S}{\partial L}\Big)_T=-\Big(\frac{\partial f}{\partial T}\Big)_L=-\frac{\partial(f,L)}{\partial(T,L)}&amp;=-\frac{\partial(f,L)}{\partial(f,T)}\frac{\partial(f,T)}{\partial(T,L)}\\
&amp;=\Big(\frac{\partial L}{\partial T}\Big)_f\Big(\frac{\partial f}{\partial L}\Big)_T
\end{align*}</span> 因为 <span class="tex-math">\left(\frac{\partial L}{\partial T}\right)_f&lt;0</span>，因此 <span class="tex-math">\left(\frac{\partial S}{\partial L}\right)_T&lt;0</span>，所以等温下，熵是棒长 <span class="tex-math">L</span> 的减函数。 <span class="tex-math tex-display">\Big(\frac{\partial S}{\partial f}\Big)_T=\frac{\partial(S,T)}{\partial(f,T)}=\frac{\partial(S,T)}{\partial(L,T)}\frac{\partial(L,T)}{\partial(f,T)}=\Big(\frac{\partial S}{\partial L}\Big)_T\Big/\Big(\frac{\partial f}{\partial L}\Big)_T&lt;0</span> 因此等温下，熵也是拉力 <span class="tex-math">f</span> 的减函数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\Big(\frac{\partial T}{\partial L}\Big)_S=\frac{\partial(T,S)}{\partial(L,S)}=\frac{\partial(T,S)}{\partial(T,L)}\frac{\partial(T,L)}{(L,S)}=-\Big(\frac{\partial S}{\partial L}\Big)_T\Big/\Big(\frac{\partial S}{\partial T}\Big)_L&gt;0</span> 因此绝热拉伸时，温度上升。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
C(T)&amp;=T\Big(\frac{\partial S}{\partial T}\Big)_f\Big|_{f=0}\\
S(T,L_0)&amp;=S(T,f=0)=S_0+\int_{T_0}^T\frac{C(\tau)}{\tau}d\tau
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\Big(\frac{\partial S}{\partial L}\Big)_T&amp;=-\Big(\frac{\partial f}{\partial T}\Big)_L=A\Big(\frac{L}{L_0}-\frac{L_0^2}{L^2}\Big)-AT\Big(\frac{L}{L_0^2}+2\frac{L_0}{L^2}\Big)L_0'\\
S(T,L)&amp;=S(T,L_0)+\int_{L_0}^LA\Big(\frac{l}{L_0}-\frac{L_0^2}{l^2}\Big)-AT\Big(\frac{l}{L_0^2}+2\frac{L_0}{l^2}\Big)L_0'dl\\
&amp;=S(T,L_0)+A\Big[\frac{L^2-L_0^2}{2L_0}+L_0^2\Big(\frac1L-\frac1{L_0}\Big)\Big]\\
&amp;\quad-AT\Big[\frac{L^2-L_0^2}{2L_0^2}-2L_0\Big(\frac1L-\frac1{L_0}\Big)\Big]L_0'\\
&amp;=S(T,L_0)+A\Big(\frac{L^2}{2L_0}+\frac{L_0^2}{L}\Big)-AT\Big(\frac{L^2}{2L_0^2}-\frac{2L_0}{L}\Big)L_0'-\frac{3AL_0}{2}-\frac{3ATL_0'}{2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\Gamma&amp;=V\Big(\frac{\partial p}{\partial U}\Big)_V=V\frac{\partial(p,V)}{\partial(U,V)}=V\frac{\partial(p,V)}{\partial(T,V)}\partial(U,V)=V\frac{\partial(p,V)}{\partial(p,T)}\frac{\partial(p,T)}{\partial(T,V)}\Big/\Big(\frac{\partial U}{\partial T}\Big)_V\\
&amp;=-V\Big(\frac{\partial V}{\partial T}\Big)_p\Big/\Big[\Big(\frac{\partial V}{\partial p}\Big)_TC_V\Big]=\frac{V\alpha}{\kappa_TC_V}=\text{\textcircled{1}}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\text{\textcircled{2}}&amp;=\frac{1}{T\kappa_S}\Big(\frac{\partial T}{\partial p}\Big)_S=\frac1T(-V)\Big(\frac{\partial p}{\partial V}\Big)_S\Big(\frac{\partial T}{\partial p}\Big)_S=\frac{-V}{T}\frac{\partial(p,S)}{\partial(V,S)}\frac{\partial(T,S)}{\partial(p,S)}=-\frac VT\frac{\partial(T,S)}{\partial(V,S)}\\
&amp;=-\frac VT\frac{\partial(T,S)}{\partial(p,V)}\frac{\partial(p,V)}{\partial(U,V)}\frac{\partial(U,V)}{\partial(V,S)}=-\frac VT\Big(\frac{\partial p}{\partial U}\Big)_V(-)T=\Gamma
\end{align*}</span> <span class="tex-math tex-display">\text{\textcircled{3}}=V\frac{\partial(S,T)}{\partial(V,T)}\frac{\partial(T,V)}{\partial(S,V)}=-V\frac{\partial(S,T)}{\partial(S,V)}=-V\frac{\partial(T,S)}{\partial(V,S)}=T\Gamma\neq\Gamma</span> <span class="tex-math tex-display">\begin{align*}
\text{\textcircled{4}}&amp;=\frac{\alpha}{C_p}=\frac1V\frac{\partial(V,p)}{\partial(T,p)}\frac1T\frac{\partial(T,p)}{\partial(S,p)}=\frac{1}{VT}\frac{\partial(V,p)}{\partial(S,p)}=\frac{1}{VT}\frac{\partial(S,T)}{\partial(S,p)}\\
&amp;=\frac{1}{VT}\frac{\partial(S,T)}{\partial(S,V)}\frac{\partial(S,V)}{\partial(S,p)}=-\frac{\Gamma}{V^2}\Big(\frac{\partial V}{\partial p}\Big)_S=\frac{\Gamma}{V\kappa_S}\neq\Gamma
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>临界点 <span class="tex-math tex-display">\begin{align*}
0&amp;=\Big(\frac{\partial p}{\partial V}\Big)_T=-\frac{RT}{(V-b)^2}+\frac{2a}{V^3}\\
0&amp;=\Big(\frac{\partial^2p}{\partial V^2}\Big)_T=\frac{2RT}{(V-b)^3}-\frac{6a}{V^4}\\
\frac{V-b}{2}&amp;=\frac V3\qquad\qquad\Rightarrow\qquad\qquad V_c=3b\\
T_C&amp;=\frac{8a}{27bR}\\
p_c&amp;=\frac{a}{27b^2}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\frac{p}{p_c}&amp;=\frac{RT_c}{p_cV_c}\frac{(T/T_c)}{(V/V_c-b/V_c)}-\frac{a}{p_cV_c^2}\frac{1}{(V/V_c)^2}\\
&amp;=\frac{8(T/T_c)}{3(V/V_c)-1}-\frac{3}{(V/V_c)^2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
dF&amp;=-SdT-pdV\\
\Big(\frac{\partial C_V}{\partial V}\Big)_T&amp;=T\frac{\partial^2S}{\partial V\partial T}=T\frac{\partial^2S}{\partial T\partial V}=T\Big(\frac{\partial^2p}{\partial T^2}\Big)_V=0\Rightarrow C_V\equiv C\\
C_p&amp;=T\Big(\frac{\partial S}{\partial T}\Big)_p=T\frac{\partial(S,p)}{\partial(T,p)}=T\frac{\partial(S,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
&amp;=T\Big[\Big(\frac{\partial S}{\partial T}\Big)_V\Big(\frac{\partial p}{\partial V}\Big)_T-\Big(\frac{\partial S}{\partial V}\Big)_T\Big(\frac{\partial p}{\partial T}\Big)_V\Big]\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
&amp;=C_V-T\Big(\frac{\partial p}{\partial T}\Big)_V^2\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
&amp;=C-T\frac{64}{(3V-1)^2}\Big/\Big[-24T/(3V-1)^2+6/V^3\Big]\\
&amp;=C+\frac{32T}{12T-3(3V-1)^2/V^3}=C+\frac83\frac{T}{T-(3V-1)^2/(4V^3)}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Widom line <span class="tex-math tex-display">0=\Big(\frac{\partial C_p}{\partial p}\Big)_T=\frac{\partial(C_p,T)}{\partial(p,T)}=\frac{\partial(C_p,T)}{\partial(V,T)}\frac{\partial(V,T)}{\partial(p,T)}=\Big(\frac{\partial C_p}{\partial V}\Big)_T\Big/\Big(\frac{\partial p}{\partial V}\Big)_T</span> 在超临界区 <span class="tex-math">\left(\frac{\partial p}{\partial V}\right)_T</span> 有限且不为零，因此上式等价为 <span class="tex-math tex-display">\begin{align*}
0&amp;=\Big(\frac{\partial C_p}{\partial V}\Big)_T=\frac83\frac{T}{[T-(3V-1)^2/V^3]^2}\Big[\frac{6(3V-1)}{V^3}-\frac{3(3V-1)^2}{V^4}\Big]\\
0&amp;=\Big[\frac{6(3V-1)}{V^3}-\frac{3(3V-1)^2}{V^4}\Big]\qquad\qquad\Rightarrow\qquad\qquad V_W=1\\
p_W&amp;=\frac{8T_W}{3V_W-1}-\frac{3}{V_W^2}=4T_W-3
\end{align*}</span></p>
<p>Widom line 另一种算法 <span class="tex-math tex-display">\begin{align*}
dG&amp;=-SdT+Vdp\\
0&amp;=\Big(\frac{\partial C_p}{\partial p}\Big)_T=T\frac{\partial^2S}{\partial p\partial T}=T\frac{\partial^2S}{\partial T\partial p}=-T\Big(\frac{\partial^2V}{\partial T^2}\Big)_p\\
\alpha&amp;=-\Big(\frac{\partial V}{\partial T}\Big)_p=-\frac{\partial(V,p)}{\partial(T,p)}=-\frac{\partial(V,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
&amp;=\Big(\frac{\partial p}{\partial T}\Big)_V\Big/\Big(\frac{\partial p}{\partial V}\Big)_T\\
0&amp;=\Big(\frac{\partial\alpha}{\partial T}\Big)_p=\frac{\partial(\alpha,p)}{\partial(T,p)}=\frac{\partial(\alpha,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
0&amp;=\frac{\partial(\alpha,p)}{\partial(T,V)}=\Big(\frac{\partial\alpha}{\partial T}\Big)_V\Big(\frac{\partial p}{\partial V}\Big)_T-\Big(\frac{\partial\alpha}{\partial V}\Big)_T\Big(\frac{\partial p}{\partial T}\Big)_V\\
&amp;=\frac{\partial^2p}{\partial T^2}-\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\frac{\partial^2p}{\partial T\partial V}-\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\frac{\partial^2}{\partial T\partial V}+\left[\frac{\bigl(\frac{\partial p}{\partial T}\bigr)_V}{\bigl(\frac{\partial p}{\partial V}\bigr)_T}\right]^2\frac{\partial^2p}{\partial V^2}\\
&amp;=\frac{\partial^2p}{\partial T^2}-2\alpha\frac{\partial^2p}{\partial T\partial V}+\alpha^2\frac{\partial^2p}{\partial V^2}\\
0&amp;=-\frac2\alpha\frac{\partial^2p}{\partial T\partial V}+\frac{\partial^2p}{\partial V^2}\\
&amp;=-2\frac{\frac{-24T}{(3V-1)^2}+\frac{6}{V^3}}{8/(3V-1)}\frac{-24}{(3V-1)^2}+\frac{144T}{(3V-1)^3}-\frac{18}{V^4}\\
&amp;=6\Big[-\frac{24T}{(3V-1)^3}+\frac{6}{V^3(3V-1)}\Big]+\frac{144T}{(3V-1)^3}-\frac{18}{V^4}\\
0&amp;=\frac{2}{3V-1}-\frac1V\Rightarrow V_W=1\\
p_W&amp;=\frac{8T_W}{3V_W-1}-\frac{3}{V_W^2}=4T_W-3
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>临界点下点变线（原文如此）经过临界点，斜率为 4；临界点以上的 Widom 线也经过临界点，斜率也是 4。因此 Widom 线可以看成是相变线的延续。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
d\mu&amp;=-sdT+vdp\\
\mu(T,p)&amp;=\mu(T,p_0)+\int_{p_0}^pvdp=\mu(T,p_0)+\int_{p_0}^p\frac{RT}{p}dp\\
&amp;=\mu(T,p_0)+RT\ln p-RT\ln p_0=\mu_0(T)+RT\ln p
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>达到平衡时，二氧化碳在不同部分的化学势相同，因此 <span class="tex-math tex-display">\begin{align*}
&amp;\mu(T,p)=\mu_0(T)+RT\ln p=\mu^s(T,p,x)=\mu^c(T,p)+RT\ln x\\
&amp;RT\ln x=\mu_0(T)-\mu^c(T,p)+RT\ln p\\
&amp;x_i=pe^{[\mu_0(T)-\mu_i^c(T,p)]/(RT)}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由于 <span class="tex-math">\mu^c</span> 随压强变化比较小，因此溶解度和近乎压强成正比。打开密封汽水后气压减小，溶解度减小。因此二氧化碳会从溶液中分离出来，由此产生气泡。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{gather*}
d\mu_i=-S_idT+V_idp-\mu_0V_iM_idH\\
\Delta\mu_i=-S_i\Delta T+V_i\Delta p-\mu_0V_iM_iH
\end{gather*}</span> 等压、固体-液体共存时 <span class="tex-math tex-display">\begin{align*}
&amp;-S_SdT-\mu_0V_SM_SdH=-S_LdT-\mu_0V_LM_LdH\\
&amp;dT=-\mu_0\frac{V_LM_L-V_SM_S}{S_L-S_S}dH=-\mu_0\frac{V_L\chi_L-V_S\chi_S}{S_L-S_L}HdH\\
&amp;\Delta T=-\mu_0\frac{T(V_L\chi_L-V_S\chi_S)}{2L_{LS}}H^2
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>三相点 <span class="tex-math tex-display">\begin{align*}
&amp;-S_SdT+V_Sdp-\mu_0V_SM_SdH=-S_LdT+V_Ldp-\mu_0V_LM_LdH\\
&amp;-S_SdT+V_Sdp-\mu_0V_SM_SdH=-S_GdT+V_Gdp-\mu_0V_GM_GdH\\
&amp;(S_L-S_S)\frac{dT}{dH}-(V_L-V_S)\frac{dp}{dH}=-\mu_0(V_LM_L-V_SM_S)\\
&amp;(S_G-S_S)\frac{dT}{dH}-(V_G-V_S)\frac{dp}{dH}=-\mu_0(V_GM_G-V_SM_S)\\
&amp;\frac{dT}{dH}=-\mu_0\frac{(V_G-V_S)(V_LM_L-V_SM_S)-(V_L-V_S)(V_GM_G-V_SM_S)}{(S_L-S_S)(V_G-V_S)-(S_G-S_S)(V_L-V_S)}\\
&amp;\Delta T=-\mu_0\frac{(V_G-V_S)(V_L\chi_L-V_S\chi_S)-(V_L-V_S)(V_G\chi_G-V_S\chi_S)}{2[(S_L-S_S)(V_G-V_S)-(S_G-S_S)(V_L-V_S)]}H^2
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
