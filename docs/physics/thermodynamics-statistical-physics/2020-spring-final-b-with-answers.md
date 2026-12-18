---
title: "2020 年春季学期热力学与统计物理（A）期末试卷（B 卷）及参考解答"
---

# 2020 年春季学期热力学与统计物理（A）期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2020-spring-final-b) / [答案](/physics/thermodynamics-statistical-physics/2020-spring-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2020-spring-final-b-with-answers.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2020-spring-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2020-spring-final-b/2020-spring-final-b.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2020-spring-final-b-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2020-spring-final-b-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系： <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^\infty x^2e^{-x^2}dx=\frac{\sqrt{\pi}}{4}\text{；} &amp;&amp; \int_0^\infty e^{-x^2}dx=\frac{\sqrt{\pi}}{2}\text{；}\\
&amp;\int_0^\infty \frac{x^3}{e^x-1}dx=\frac{\pi^4}{15}\text{；} &amp;&amp; \int_0^\infty x^2\ln(1-e^{-x})\,dx=-\frac{\pi^4}{45}\text{。】}
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>一气体由 <span class="tex-math">N</span> 个质量为 <span class="tex-math">m</span> 的经典粒子组成，粒子处于体积为 <span class="tex-math">V</span> 的容器中。把该气体当成理想气体，忽略粒子之间的相互作用。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时系统的单粒子配分函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z&amp;=\int e^{-\beta\varepsilon(\mathbf{p})}\frac{d^3rd^3p}{h^3}=\frac{4\pi V}{h^3}\int_0^\infty p^2e^{-p^2/(2mk_BT)}dp\\
&amp;=\frac{4\pi V}{h^3}\bigl(2mk_BT\bigr)^{3/2}\int_0^\infty x^2e^{-x}dx=V\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求该理想气体的状态方程。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">p=\frac{N}{k_BT}\Bigl(\frac{\partial\ln z}{\partial V}\Bigr)_T=\frac{Nk_BT}{V}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统的内能。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">U=-N\Bigl(\frac{\partial\ln z}{\partial T}\Bigr)_V=\frac{3Nk_BT}{2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求系统的熵。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S&amp;=Nk_B\ln z+\frac{U}{T}-k_B\ln N!\\
&amp;=Nk_B\ln\Bigl[V\Bigl(\frac{2\pi mk_BT}{h^2}^{3/2}\Bigr)\Bigr]+\frac{3Nk_B}{2}-k_B(N\ln N-N)\\
&amp;=Nk_B\ln\Bigl[\frac{V}{N}\Bigl(\frac{2\pi mk_BT}{h^2}^{3/2}\Bigr)\Bigr]+\frac{5Nk_B}{2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>同上题，考虑相互作用后，当气体的浓度趋于零时仍然可以当成理想气体；当浓度有限大时，气体的状态方程可以用 van der Waals 方程近似， <span class="tex-math tex-display">\Bigl(p+\frac{aN^2}{V^2}\Bigr)(V-Nb)=Nk_BT,</span> 其中 <span class="tex-math">a,b</span> 为大于零的常数。利用上题结果。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的内能。</p>
<p><strong>【解答】</strong> 保持粒子数不变，体积趋于无穷大时恢复到理想气体 <span class="tex-math tex-display">\begin{align*}
&amp;dF=-SdT-pdV\\[4pt]
&amp;\Bigl(\frac{\partial U}{\partial V}\Bigr)_T=\Bigl(\frac{\partial[F+TS]}{\partial V}\Bigr)_T=\Bigl(\frac{\partial F}{\partial V}\Bigr)_T+T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T=-p+T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\\
&amp;=-\frac{Nk_BT}{V-Nb}+\frac{aN^2}{V^2}+\frac{Nk_BT}{V-Nb}=\frac{aN^2}{V^2}\\
&amp;U(V,T)=U(\infty,T)+\int_\infty^V a\frac{N^2}{V^2}dV=\frac{3Nk_BT}{2}-\frac{aN^2}{V}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求体系的熵。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\Bigl(\frac{\partial S}{\partial V}\Bigr)_T=\Bigl(\frac{\partial p}{\partial T}\Bigr)_v=\Bigl(\frac{\partial}{\partial T}\Bigr)_V\Bigl(\frac{Nk_BT}{V-Nb}-\frac{aN^2}{V^2}\Bigr)=\frac{Nk_B}{V-Nb}\\
&amp;S(V,T)-S(V_0,T)=\int_{V_0}^V\frac{Nk_B}{V-Nb}dV=Nk_B\ln\frac{V-Nb}{V_0-Nb}\\
&amp;S(V,T)=Nk_B\ln\frac{V-Nb}{N}\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}+\frac{5Nk_B}{2}+\lim_{V_0\to\infty}Nk_B\ln\frac{V_0}{V_0-Nb}\\
&amp;\phantom{S(V,T)}=Nk_B\ln\frac{V-Nb}{N}\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}+\frac{5Nk_B}{2}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统的等容热容。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">C_v=\Bigl(\frac{\partial U}{\partial T}\Bigr)_V=\frac{3Nk_B}{2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求系统的等压热容。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
p&amp;=\frac{Nk_BT}{V-Nb}-\frac{aN^2}{V^2}\\
C_p&amp;=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_p=T\frac{\partial(S,p)}{\partial(T,p)}=T\frac{\partial(S,p)}{\partial(T,V)}\frac{\partial(T,V)}{\partial(T,p)}\\
&amp;=T\Bigl[\Bigl(\frac{\partial S}{\partial T}\Bigr)_V\Bigl(\frac{\partial p}{\partial V}\Bigr)_T-\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\Bigr]\Bigl(\frac{\partial V}{\partial p}\Bigr)_T\\
&amp;=T\Bigl(\frac{\partial S}{\partial T}\Bigr)_V-T\Bigl(\frac{\partial S}{\partial V}\Bigr)_T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V\Bigl(\frac{\partial V}{\partial p}\Bigr)_T\\
&amp;=C_v-T\Bigl(\frac{\partial p}{\partial T}\Bigr)_V^{2}\Big/\Bigl(\frac{\partial p}{\partial V}\Bigr)_T\\
&amp;=\frac{3Nk_B}{2}-\frac{(Nk_B)^2T}{(V-Nb)^2}\Big/\Bigl[-\frac{Nk_BT}{(V-Nb)^2}+\frac{2aN^2}{V^3}\Bigr]\\
&amp;=\frac{3Nk_B}{2}+\frac{Nk_B}{1-2aN(V-Nb)^2/(k_BTV^3)}\\
&amp;=\frac{5Nk_B}{2}+\frac{2aN(V-Nb)^2}{k_BTV^3-2aN(V-Nb)^2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>体积为 V 的空腔里的平衡电磁辐射可以当成处于热平衡的无相互作用的光子气体。光子的色散关系为：<span class="tex-math">\varepsilon(\mathbf{p})=c|\mathbf{p}|</span>，其中 <span class="tex-math">\mathbf{p}</span> 为光子动量，<span class="tex-math">c</span> 为真空光速。每个光子可与处于两种偏振状态。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出单位体积里光子的态密度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\Omega(\varepsilon)=2\times\int\delta(\varepsilon-cp)\frac{d^3rd^3p}{h^3}=2V\times4\pi\int_0^\infty\delta(\varepsilon-cp)p^2dp=\frac{8\pi V}{c^3h^3}\varepsilon^2</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请证明温度为 <span class="tex-math">T</span> 时，光子气体的内能 <span class="tex-math">U(T,V)=u(T)V</span>，其中 <span class="tex-math">u(T)</span> 正比于 <span class="tex-math">T^4</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U(T,V)&amp;=\int\Omega(\varepsilon)n(\varepsilon)\varepsilon\,d\varepsilon=\int_0^\infty\frac{8\pi V}{c^3h^3}\frac{\varepsilon^3}{e^{\beta\varepsilon}-1}d\varepsilon\\
&amp;=\frac{8\pi V(k_BT)^4}{c^3}\int_0^\infty\frac{x^3}{e^x-1}dx=\frac{8\pi^5(k_BT)^4}{15c^3h^3}\times V
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>请证明光子气体的压强 <span class="tex-math">p(T,V)=u(T)/3</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\ln\Xi&amp;=-\int\Omega(\varepsilon)\ \ln[1-e^{-\beta\varepsilon}]\,d\varepsilon=-\frac{8\pi V}{c^3h^3}\int\ln[1-e^{-\beta\varepsilon}]\varepsilon^2\,d\varepsilon\\
&amp;=-\frac{8\pi V}{c^3h^3}\frac{\varepsilon^3}{3}\ln[1-e^{-\beta\varepsilon}]\Big|_0^\infty+\frac{8\pi\beta V}{3c^3h^3}\int_0^\infty\frac{\varepsilon^3}{e^{\beta\varepsilon}-1}\ d\varepsilon\\
&amp;=\beta U(T,V)/3=\frac{u(T)}{3k_BT}V\\
p&amp;=\frac{1}{\beta}\Bigl(\frac{\partial\ln\Xi}{\partial V}\Bigr)_\beta=u(T)/3
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某热机以光子气体为工作物质在温度为 <span class="tex-math">T_1</span> 的热源和 <span class="tex-math">T_2</span> 的冷源之间做理想 Carnot 循环。利用上题结果：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在 <span class="tex-math">p-V</span> 图上画出循环过程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求每个过程对外做功和吸热的量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求该热机的工作效率。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{align*}
U&amp;=u(T)V=aT^4V\qquad\qquad p=\frac{u}{3}=\frac{aT^4}{3}\\
\ln\Xi&amp;=\frac{u(T)}{3k_BT}V=\frac{aT^4}{3k_BT}V\\
S&amp;=k_B\ln\Xi+\frac{U}{T}=\frac{4u}{3T}V=\frac{4a}{3}T^3V\\
const\equiv S&amp;=\frac{4a}{3}\Bigl(\frac{3p}{a}\Bigr)^{3/4}V\qquad\qquad\text{可逆绝热过程}\\
&amp;=b\,p^{3/4}V\Rightarrow p\propto V^{4/3}
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>等温膨胀过程 <span class="tex-math tex-display">\begin{align*}
W_{12}&amp;=\int_{V_1}^{V_2}pdV=p_1(V_2-V_1)=\frac{a}{3}T_1^4(V_2-V_1)\\
Q_{12}&amp;=\Delta U_{12}+W_{12}=u(T_1)(V_2-V_1)+p_1(V_2-V_1)=\frac{4a}{3}T_1^4(V_2-V_1)
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>绝热膨胀过程 <span class="tex-math tex-display">\begin{align*}
T_1^3V_2&amp;=T_2^3V_3\\
Q_{23}&amp;=0\\
W_{23}&amp;=\Delta U_{23}=U(T_2,V_3)-U(T_1,V_2)=a(T_2^4V_3-T_1^4V_2)
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>等温压缩 <span class="tex-math tex-display">\begin{align*}
W_{34}&amp;=\int_{V_3}^{V_4}pdV=p_2(V_4-V_3)=\frac{a}{3}T_2^4(V_4-V_3)\\
Q_{34}&amp;=\Delta U_{34}+W_{34}=\frac{4a}{3}T_2^4(V_4-V_3)
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>绝热压缩 <span class="tex-math tex-display">\begin{align*}
T_1^3V_1&amp;=T_2^3V_4\\
Q_{41}&amp;=0\\
W_{41}&amp;=\Delta U_{41}=U(T_1,V_1)-U(T_2,V_4)=a(T_1^4V_1-T_2^4V_4)
\end{align*}</span></p>
</dd>
</dl>
<p>2. 对外总做功 <span class="tex-math tex-display">\begin{align*}
W&amp;=W_{12}+W_{23}+W_{34}+W_{41}=\frac{4a}{3}[T_1^4(V_2-V_1)-T_2^4(V_3-V_4)]\\
&amp;=\frac{4a}{3}[T_1^4(V_2-V_1)-T_2\times T_2^3(V_3-V_4)]=\frac{4a}{3}[T_1^4(V_2-V_1)-T_2\times T_1^3(V_2-V_1)]\\
&amp;=\frac{4a}{3}(T_1-T_2)T_1^3(V_2-V_1)\\
\eta&amp;=\frac{W}{Q_{12}}=\frac{T_1-T_2}{T_1}=1-\frac{T_2}{T_1}
\end{align*}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>一晶格里有 <span class="tex-math">N</span> 个格点，由于相互作用，每个格点上最多只能有一个电子。当格点没有电子时，能量为 <span class="tex-math">0</span>；有电子时能量为 <span class="tex-math">\varepsilon</span>。每个电子可以处于自旋向上或者向下两种状态。格点之间距离比较远，电子在格点之间的跃迁可以忽略不计。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span>，化学势为 <span class="tex-math">\mu</span> 时，电子的巨配分函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\Xi=\Bigl[1+2e^{-\beta(\varepsilon-\mu)}\Bigr]^N=Z^N</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求系统的平均电子数及其电子数的涨落。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
N_e&amp;=\Bigl(\frac{\partial\ln\Xi}{\partial\beta\mu}\Bigr)_\beta=N\Bigl(\frac{\partial\ln Z}{\partial\beta\mu}\Bigr)_\beta\\
&amp;=N\frac{2e^{-\beta(\varepsilon-\mu)}}{1+2e^{-\beta(\varepsilon-\mu)}}=\frac{N}{1+e^{\beta(\varepsilon-\mu)}/2}\\
\Delta N_e^2&amp;=\frac{\partial^2\ln\Xi}{\partial(\beta\mu)^2}=\Bigl(\frac{\partial N_e}{\partial\beta\mu}\Bigr)_\beta\\
&amp;=\frac{Ne^{\beta(\varepsilon-\mu)}/2}{[1+e^{\beta(\varepsilon-\mu)}/2]^2}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求系统的内能和熵。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U&amp;=-\Bigl(\frac{\partial\ln\Xi}{\partial\beta}\Bigr)_{\beta\mu}=\frac{N\times2\varepsilon e^{-(\beta\varepsilon-\mu)}}{1+e^{-(\beta\varepsilon-\mu)}}=\frac{N\varepsilon}{1+e^{\beta(\varepsilon-\mu)}/2}\\
S&amp;=k_B[\ln\Xi+\beta U-\beta\mu N_e]=Nk_B\Bigl\{\ln[1+2e^{-\beta(\varepsilon-\mu)}]+\frac{\beta(\varepsilon-\mu)}{1+e^{\beta(\varepsilon-\mu)}/2}\Bigr\}
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
