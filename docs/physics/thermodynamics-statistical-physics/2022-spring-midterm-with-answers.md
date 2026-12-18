---
title: "2022 年春季学期热力学与统计物理（A）期中试卷及参考解答"
---

# 2022 年春季学期热力学与统计物理（A）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2022-spring-midterm) / [答案](/physics/thermodynamics-statistical-physics/2022-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2022-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>考虑一个氢汽车的加气问题。假设在加气站里氢气存储在压强保持在 200 个大气压、温度为室温（300K）的大储气罐里。加气过程可等效为大储气罐压强不变的气体注入过程。加气前车上气瓶的压强为 1 个大气压，温度也为室温。过一个绝热的管把储气罐和气瓶连在一起，当二者压强相等时加气结束。把氢气当成是理想气体，室温附近摩尔等容热容为 <span class="tex-math">5R/2</span>。</p>
<p>【提示：理想气体常数 <span class="tex-math">R=8.31\ \mathrm{J/(mol\cdot K)}</span>，一个大气压为 <span class="tex-math">1\times10^{5}\ \mathrm{Pa}</span>。】</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果采用快速充气，那么充气过程和外界的热交换可以忽略不计。假设车上气瓶体积为 200 升，求用此方案加入氢气的摩尔数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
pV&amp;=NRT\\
U&amp;=Nu=Nc_VT=N\frac{5R}{2}T=\frac52NRT=\frac52pV
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\Delta U&amp;=U_f-U_i=N_fu_f-N_iu_i=\frac52(p_fV-p_iV)\\
&amp;=\Delta Nu_i+p_f\Delta V=\Delta Nu_i+p_f\Delta NRT_i/p_f=\Delta N(u_i+RT_i)=\frac72\Delta NRT_i\\
\Delta N&amp;=\frac{5(p_fV-p_iV)}{7RT_i}=1.155\times10^{3}\,(\mathrm{mol})\\
N_i&amp;=p_iV/RT_i=8.13\,(\mathrm{mol})\qquad N_f=N_i+\Delta N=1.163\times10^{3}\,(\mathrm{mol})
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>为了安全起见，加气过程中气体温度不能超过 80<span class="tex-math">^\circ</span>C。那么是否可以采用上述的快速充气？请说明理由。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">T_f=p_fV/(N_fR)=419.16\,(\mathrm{K})=146\,(^\circ\mathrm{C})</span> 快速加气结束后温度超过 80 <span class="tex-math">^\circ</span>C，因此不能采用这种加气方案。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当车上气体温度达到 80<span class="tex-math">^\circ</span>C 后降低加气速度，以保持气瓶内气体温度不变。求此方案下加入氢气的摩尔数。</p>
<p><strong>【解答】</strong> <span class="tex-math">T_f=80^\circ\mathrm{C}=353.16\,\mathrm{K}</span> <span class="tex-math tex-display">\begin{gather*}
N_fRT_f=p_fV\qquad N_f=1.381\times10^{3}\,(\mathrm{mol})\\
\Delta N=N_f-N_i=1.373\times10^{3}\,(\mathrm{mol})
\end{gather*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>开启暖气后，一个体积为 <span class="tex-math">V</span> 的房间的温度从 <span class="tex-math">T_i</span> 升高到 <span class="tex-math">T_f</span>。室内空气的压强保持在一个大气压，把空气当成理想气体。N 摩尔空气，在温度为 <span class="tex-math">T</span>，体积为 <span class="tex-math">V</span> 时的熵为 <span class="tex-math tex-display">S=N\Bigl[s_0+\frac{5R}{2}\ln T+R\ln\frac{V}{N}\Bigr],</span> 其中 <span class="tex-math">s_0</span> 为常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求暖气开启前后室内空气的内能改变。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
C_V=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_{NV}=5NR/2\\
U(T,V,N)=U(T)=\int_0^T C_V\tau=N[5RT/2+u_0]
\end{gather*}</span> <span class="tex-math">u_0</span> 为零温时的摩尔内能，通常取为零。 <span class="tex-math tex-display">\begin{align*}
pV&amp;=N_iRT_i=N_fRT_f\qquad\qquad N_f=N_i(T_f/T_i)\\
\Delta U&amp;=N_fu_0-N_iu_0+\frac52[N_fRT_f-N_iRT_i]=N_fu_0-N_iu_0+\frac52(pV-pV)\\
&amp;=N_fu_0-N_iu_0
\end{align*}</span> 注：<span class="tex-math">u_0=0</span> 时，<span class="tex-math">\Delta U=0</span>。按照这种回答也给分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求暖气开启前后室内空气的熵改变 <span class="tex-math">\Delta S</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\Delta S&amp;=N_f\Bigl[s_0+\frac{5R}{2}\ln T_f+R\ln\frac{V}{N_f}\Bigr]-N_i\Bigl[s_0+\frac{5R}{2}\ln T_i+R\ln\frac{V}{N_i}\Bigr]\\
&amp;=(N_f-N_i)s_0+\frac{5RN_f}{2}\ln T_f-\frac{5RN_i}{2}\ln T_i+N_fR\ln\frac{V}{N_f}-N_iR\ln\frac{V}{N_i}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>不考虑漏热，求此过程中暖气提供的热量 <span class="tex-math">\Delta Q</span>。</p>
<p><strong>【解答】</strong> 气体从暖气中吸热，保持压强不变， <span class="tex-math tex-display">\begin{gather*}
\text{đ}Q=N(T)c_pdT\\
\Delta Q=\int_{T_i}^{T_f}\frac{pV}{RT}c_pdT=\frac{pV}{R}c_p\ln\frac{T_f}{T_i}
\end{gather*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">T_f\Rightarrow T_i=T</span> 时，上一小问中的热量 <span class="tex-math">\Delta Q</span> 和 <span class="tex-math">T\Delta S</span> 之间有什么差别？为何会出现这种差别？</p>
<p><strong>【解答】</strong> 温度升高时，有部分气体漏到屋外，因此导致 <span class="tex-math tex-display">dS=\frac{dU}{T}+\frac{p}{T}dV-\frac{\mu}{T}dN=\frac{dH}{T}-Vdp-\frac{\mu}{T}dN</span> 考虑气体熵改变时，除了吸热之外（<span class="tex-math">\Delta H</span>）的贡献，还需要考虑物质的量改变的贡献。因此 <span class="tex-math">\Delta Q</span> 和 <span class="tex-math">T\Delta S</span> 并不相同。<span class="tex-math">\Delta S=\frac{\Delta Q}{T}-\frac{\mu}{T}\Delta N</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>低温下，某顺磁盐的 Gibbs 函数为 <span class="tex-math tex-display">G(T,H)=-CNT^3-Nk_BT\ln 2\cosh\frac{\mu H}{k_BT}</span> 其中 <span class="tex-math">N</span> 为粒子数，<span class="tex-math">T</span> 为温度，<span class="tex-math">H</span> 为磁场强度，<span class="tex-math">C</span>，<span class="tex-math">\mu</span> 和 <span class="tex-math">k_B</span> 分别为常数，粒子磁矩和 Boltzmann 常数。</p>
<p>【提示：磁性系统的元功表达式为 <span class="tex-math">\text{đ}W=-Hd\mu_0M</span>。】</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">C_H</span> 和 <span class="tex-math">C_M</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S&amp;=-\Bigl(\frac{\partial G}{\partial T}\Bigr)_H=3NCT^2+Nk_B\ln2\cosh\frac{\mu H}{k_BT}-Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu H}{k_BT^2}\\
&amp;=3NCT^2+Nk_B\ln2\cosh\frac{\mu H}{k_BT}-\frac{N\mu H}{T}\tanh\frac{\mu H}{k_BT}\\
C_H&amp;=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_H=6NCT^2-Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu H}{k_BT^2}+\frac{N\mu H}{T}\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\\
&amp;\quad+N\frac{(\mu H)^2}{k_BT^2}\Bigl[1-\frac{\sinh^2\mu H/k_BT}{\cosh^2\mu H/k_BT}\Bigr]\\
&amp;=6NCT^2+\frac{Nk_B}{\cosh^2(\mu H/k_BT)}\Bigl(\frac{\mu H}{k_BT}\Bigr)^2
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
dG&amp;=-SdT-\mu_0MdH\\
\mu_0M&amp;=-\Bigl(\frac{\partial G}{\partial H}\Bigr)_T=Nk_BT\frac{\sinh\mu H/k_BT}{\cosh\mu H/k_BT}\frac{\mu}{k_BT}=N\mu\tanh\mu H/k_BT\\
\Bigl(\frac{\partial\mu_0M}{\partial T}\Bigr)_H&amp;=-\frac{N\mu^2H}{k_BT^2}\frac{1}{\cosh^2\mu H/k_BT}\\
\Bigl(\frac{\partial\mu_0M}{\partial H}\Bigr)_T&amp;=\frac{N\mu^2}{k_BT}\frac{1}{\cosh^2\mu H/k_BT}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
C_M&amp;=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_M=T\frac{\partial(S,M)}{\partial(T,M)}=T\frac{\partial(S,M)}{\partial(T,H)}\frac{\partial(T,H)}{\partial(T,M)}\\
&amp;=T\Bigl[\Bigl(\frac{\partial S}{\partial T}\Bigr)_H\Bigl(\frac{\partial M}{\partial H}\Bigr)_T-\Bigl(\frac{\partial S}{\partial H}\Bigr)_T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Bigr]\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
&amp;=C_H-T\Bigl(\frac{\partial S}{\partial H}\Bigr)_T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T=C_H-\mu_0T\Bigl(\frac{\partial M}{\partial T}\Bigr)_H^2\Big/\Bigl(\frac{\partial M}{\partial H}\Bigr)_T\\
&amp;=C_H-T\frac{(N\mu^2H/k_BT^2)^2}{N\mu^2/k_BT}\frac{1}{\cosh^2\mu H/k_BT}\\
&amp;=C_H-Nk_B\Bigl(\frac{\mu H}{k_BT}\Bigr)^2\frac{1}{\cosh^2\mu H/k_BT}=6NCT^2
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>保持温度为 <span class="tex-math">T</span>，等温地把磁场变成非常大（<span class="tex-math">\mu H\gg k_BT</span>），系统向环境释放的热量 <span class="tex-math">\Delta Q</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S(T,H=0)&amp;=3NCT^2+Nk_B\ln2\\
S(T,H=\infty)&amp;=3NCT^2\\
\Delta Q=T\Delta S&amp;=Nk_BT\ln2
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在上述过程完成后，绝热地把磁场变为零，求系统最低的可能温度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S(T_i,H=\infty)&amp;=S(T_f,H=0)\\
3NCT_i^2&amp;=3NCT_f^2+Nk_BT_f\ln2\\
0&amp;=\Bigl(\frac{T_f}{T_i}\Bigr)^2+\frac{T_f}{T_i}\frac{k_B}{3CT_i}\ln2-1\\
\frac{T_f}{T_i}&amp;=-\frac{k_B\ln2}{6CT_i}+\sqrt{\frac{(k_B\ln2)^2}{(6CT_i)^2}+1}\\
T_f&amp;=-\frac{k_B\ln2}{6C}+\sqrt{\frac{(k_B\ln2)^2}{(6C)^2}+T_i^2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>考虑火星上液态水的存在问题。火星上温度在 <span class="tex-math">-140^\circ</span>C 到 20<span class="tex-math">^\circ</span>C 之间；平均大气压为 600 Pa。水的相图如下。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在平均大气压下火星上是否可以有液态水存在？</p>
<p><strong>【解答】</strong> 从相图上看，压强为 600 Pa 时，水只能处于固体或者气体相，因此在平均火星大气压下，液态的纯净水不能存在。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当水里溶解了一些杂质后，液态水的化学势可近似为 <span class="tex-math tex-display">\mu_l(T,p,x)=\mu_l^0(T,p)+RT\ln(1-x)</span> 其中 <span class="tex-math">\mu_l^0(T,p)</span> 是温度为 <span class="tex-math">T</span>，压强为 <span class="tex-math">p</span> 下纯净水的化学势，<span class="tex-math">x</span> 是溶液中杂质的总摩尔浓度。假设冰和水蒸汽中都不含杂质，大体画出固定压强和杂质浓度下冰、水蒸汽、纯净水以及水溶液的化学势随温度的变化。由此判断液态水的冰点和沸点是如何改变？</p>
<p><strong>【解答】</strong> <span class="tex-math">d\mu=-sdT+vdp</span>，因此温度升高时，<span class="tex-math">\mu</span> 下降。冰、水和蒸汽的摩尔熵依次增加，因此 <span class="tex-math">\mu</span>—<span class="tex-math">T</span> 的图大体如下。<span class="tex-math">\mu_s</span> 和 <span class="tex-math">\mu_l</span> 相交点为冰点，<span class="tex-math">\mu_l</span> 和 <span class="tex-math">\mu_v</span> 相交点为沸点。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">RT\ln(1-x)&lt;0</span>，因此溶液的化学势比纯洁水要小。这导致冰点降低，沸点升高。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设 <span class="tex-math">x=0.2</span>，那么在火星的平均大气压下是否可以有液态水（溶液）存在？如果可以的话，请估计其冰点和沸点。冰–水相变潜热 <span class="tex-math">L_m\simeq6\times10^{3}\,\mathrm{J/mol}</span>，水–汽相变潜热 <span class="tex-math">L_v\simeq4\times10^{4}\ \mathrm{J/mol}</span>。</p>
<p><strong>【解答】</strong> 火星平均大气压接近水的三相点压强，取 <span class="tex-math">p=p_t</span>。 <span class="tex-math tex-display">\begin{align*}
&amp;\mu_s(T_t,p_t)=\mu_l^0(T_t,p_t)=\mu_v(T_t,p_t)\\
&amp;\mu_s(T_m,p_t)=\mu_l(T_m,p_t,x)=\mu_l^0(T_m,p_t)+RT_m\ln(1-x)\\
&amp;\mu_s(T_t+\Delta T_m,p_t)=\mu_l^0(T_t+\Delta T_m,p_t)+R(T_t+\Delta T_m)\ln(1-x)\\
&amp;\mu_s(T_t,p_t)-s_s\Delta T_m=\mu_l^0(T_t,p_t)-s_l\Delta T_m+R\Delta T_m\ln(1-x)+RT_t\ln(1-x)\\
&amp;[s_l-s_s-R\ln(1-x)]\Delta T_m=RT_t\ln(1-x)\\
&amp;\Delta T_m=\frac{RT_t\ln(1-x)}{s_l-s_t-R\ln(1-x)}=\frac{RT_t^2\ln(1-x)}{L_m-RT_t\ln(1-x)}\simeq-21\ \mathrm{K}
\end{align*}</span> 类似的 <span class="tex-math tex-display">\begin{align*}
\Delta T_v&amp;=\frac{RT_t\ln(1-x)}{s_l-s_v-R\ln(1-x)}=\frac{RT_t^2\ln(1-x)}{-L_v-RT_t\ln(1-x)}\\
&amp;=-\frac{RT_t^2\ln(1-x)}{L_v+RT_t\ln(1-x)}=2\ \mathrm{K}
\end{align*}</span> 因此水可以以溶液形式存在，冰点约为 <span class="tex-math">-20^\circ</span>C，沸点约为 2<span class="tex-math">^\circ</span>C。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>由于量子效应，黑洞可以向外辐射电磁波。一个质量为 <span class="tex-math">M</span> 的 Schwarzschild 黑洞（电中性、不旋转）的能量 <span class="tex-math">U_{BH}</span> 和熵 <span class="tex-math">S_{BH}</span> 分别为 <span class="tex-math tex-display">U_{BH}=Mc^2,\qquad S_{BH}=k_B\frac{4\pi G}{\hbar c}M^2</span> 其中 <span class="tex-math">c,k_B,G</span>，和 <span class="tex-math">\hbar</span> 分别为光速，Boltzmann 常数，引力常数，和 Planck 常数。用如下模型考虑黑洞和电磁波的平衡。一个体积为 <span class="tex-math">V</span> 的盒子里有一个质量为 <span class="tex-math">M</span> 的 Schwarzschild 黑洞，盒中的辐射和黑洞构成一个孤立系统。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设系统温度为 <span class="tex-math">T</span>，忽略黑洞的体积，利用辐射的内能 <span class="tex-math">U_R(T,V)=u(T)V</span> 以及压强 <span class="tex-math">p=u(T)/3</span> 这两个结果，证明 <span class="tex-math">U_R(T,V)=aVT^4</span>。其中 <span class="tex-math">u(T)</span> 为辐射的内能密度，只和温度有关，<span class="tex-math">a</span> 为常数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U_R&amp;=u(T)V=F+TS\qquad dF=-SdT-pdV\\
u&amp;=\Bigl(\frac{\partial U}{\partial V}\Bigr)_T=\Bigl(\frac{\partial F}{\partial V}\Bigr)_T+T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T=-p+T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V=-\frac{u}{3}+\frac{T}{3}\frac{du}{dT}\\
\frac{du}{dT}&amp;=4T\Rightarrow u(T)=aT^4\\
U_R(T,V)&amp;=aVT^4
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>黑洞可以吸收、发射辐射，但系统的总能量 <span class="tex-math">U_t=M_tc^2</span> 保持不变，其中 <span class="tex-math">M_t=M+U_R/c^2</span> 为系统（包括黑洞以及辐射）的总质量。求黑洞质量为 <span class="tex-math">M</span> 时系统的总熵 <span class="tex-math">S_t</span>。</p>
<p><strong>【解答】</strong> 辐射的等容热容和熵为 <span class="tex-math tex-display">\begin{align*}
C_V&amp;=\Bigl(\frac{\partial U_R}{\partial T}\Bigr)_V=4aVT^3\\
dS_R&amp;=\Bigl(\frac{\partial S_R}{\partial T}\Bigr)_VdT+\Bigl(\frac{\partial S_R}{\partial V}\Bigr)_TdV=\frac{C_V}{T}dT+\Bigl(\frac{\partial p}{\partial T}\Bigr)_VdV\\
&amp;=4aVT^2dT+\frac13\frac{du}{dT}dV=4aVT^2dT+\frac{4aT^3}{3}dV\\
&amp;=d\Bigl[4aVT^3/3\Bigr]\\
S_R(T,V)&amp;=4aVT^3/3
\end{align*}</span> 由此可以得到辐射熵和内能的关系 <span class="tex-math tex-display">\begin{align*}
T&amp;=(U_R/aV)^{1/4}\\
S_R&amp;=\frac{4aV}{3}T^3=\frac{4aV}{3}\Bigl(\frac{U_R}{aV}\Bigr)^{3/4}=\frac43(aV)^{1/4}U_R^{3/4}
\end{align*}</span> 黑洞质量为 <span class="tex-math">M</span> 时，辐射内能 <span class="tex-math">U_R=(M_t-M)c^2</span>，因此辐射熵为 <span class="tex-math tex-display">S_R=\frac43(aV)^{1/4}c^{3/2}(M_t-M)^{3/4}</span> 黑洞熵为 <span class="tex-math">S_B=(4\pi Gk_B/\hbar c)M^2</span>，因此总熵为 <span class="tex-math tex-display">S_t=S_R+S_B=\frac43(aV)^{1/4}c^{3/2}(M_t-M)^{3/4}+(4\pi Gk_B/\hbar c)M^2</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求达到平衡后黑洞质量 <span class="tex-math">M</span> 和体积 <span class="tex-math">V</span> 的关系。</p>
<p><strong>【解答】</strong> 孤立系统达到平衡时，系统的总熵达到极值， <span class="tex-math tex-display">\begin{align*}
0&amp;=\Bigl(\frac{\partial S_t}{\partial M}\Bigr)_{M_tV}=-(aV)^{1/4}c^{3/2}(M_t-M)^{-1/4}+(8\pi Gk_B/\hbar c)M\\
(M_t-M)^{1/4}M&amp;=\frac{a^{1/4}c^{3/2}\hbar c}{8\pi Gk_B}V^{1/4}\\
(M_t-M)M^4&amp;=\frac{ac^9\hbar^4}{(8\pi Gk_B)^4}V
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求系统总质量为 <span class="tex-math">M_t</span> 时，盒中黑洞可以稳定存在的体积 <span class="tex-math">V</span> 范围。</p>
<p><strong>【解答】</strong> 当系统总熵极大时系统是稳定的，因此 <span class="tex-math tex-display">\begin{align*}
0&amp;\ge\frac{\partial^2S_t}{\partial M^2}=-\frac{(aV)^{1/4}c^{3/2}}{4}(M_t-M)^{-5/4}+(8\pi Gk_B/\hbar c)\\
&amp;=-\frac14\frac{8\pi Gk_B}{\hbar c}\frac{M}{M_t-M}+\frac{8\pi Gk_B}{\hbar c}\\
0&amp;\ge-\frac14\frac{M}{M_t-M}+1\Rightarrow\frac{M}{M_t-M}\ge4\Rightarrow M\ge\frac45M_t\\
V&amp;\le\frac{4^4}{5^5}\frac{(8\pi Gk_B)^4}{a\hbar^4c^9}M_t^5
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
