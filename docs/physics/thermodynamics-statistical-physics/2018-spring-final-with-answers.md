---
title: "2018 年春季学期热力学与统计物理（A）期末试卷及参考解答"
---

# 2018 年春季学期热力学与统计物理（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2018-spring-final) / [答案](/physics/thermodynamics-statistical-physics/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2018-spring-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系： <span class="tex-math tex-display">\begin{gather*}
\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d}x=\sqrt{\pi/a}\,;\qquad\int_0^{\infty}x^2\mathrm{e}^{-x^2}\,\mathrm{d}x=\sqrt{\pi}/4\,;\\
\int_0^{\infty}\frac{x^{p-1}}{\mathrm{e}^x-1}\,\mathrm{d}x=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1}}{\mathrm{e}^x+1}\,\mathrm{d}x=\Bigl(1-\frac{1}{2^{p-1}}\Bigr)\Gamma(p)\zeta(p),
\end{gather*}</span> 其中 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1)=p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1)=p!</span>；<span class="tex-math">\Gamma(1/2)=\sqrt{\pi}</span>。<span class="tex-math">\zeta(p)=\sum_{n=1}^{\infty}n^{-p}</span> 是黎曼 <span class="tex-math">\zeta</span> 函数。<span class="tex-math">\zeta(3/2)\simeq2.612</span>，<span class="tex-math">\zeta(2)=\pi^2/6</span>，<span class="tex-math">\zeta(5/2)\simeq1.3415</span>，<span class="tex-math">\zeta(3)\simeq1.202</span>，<span class="tex-math">\zeta(4)=\pi^4/90</span>。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>某一系统由 <span class="tex-math">N</span> 个无相互作用的粒子组成，每个粒子可能的能级是 <span class="tex-math">\varepsilon_l=l\varepsilon</span>。其中 <span class="tex-math">\varepsilon&gt;0</span> 是常数，<span class="tex-math">l=0,1,2,\cdots</span> 为角动量量子数。第 <span class="tex-math">l</span> 个能级的简并度为 <span class="tex-math">2l+1</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求单粒子配分函数。（8分）</p>
<p><strong>【解答】</strong> 解法一： <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_{l=0}^{\infty}\omega_l\mathrm{e}^{-\beta\varepsilon_l}=\sum_l(2l+1)\mathrm{e}^{-l\beta\varepsilon}=2\sum_l l\mathrm{e}^{-l\beta\varepsilon}+\sum_l\mathrm{e}^{-l\beta\varepsilon}\\
&amp;=\Bigl[2x\partial_x\Bigl(\sum_l x^l\Bigr)+\sum_l x^l\Bigr]_{x=\mathrm{e}^{-\beta\varepsilon}}=\Bigl[\frac{2x}{(1-x)^2}+\frac{1}{1-x}\Bigr]_{x=\mathrm{e}^{-\beta\varepsilon}}\\
&amp;=\frac{1+\mathrm{e}^{-\beta\varepsilon}}{(1-\mathrm{e}^{-\beta\varepsilon})^2}
\end{align*}</span> 解法二： <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_{l=0}^{\infty}\omega_l\mathrm{e}^{-\beta\varepsilon_l}=\sum_l(2l+1)\mathrm{e}^{-l\beta\varepsilon}\\
&amp;\simeq\begin{cases}
1+3\mathrm{e}^{-\beta\varepsilon} &amp; \text{低温极限}\\[6pt]
\displaystyle\int_0^{\infty}(2x+1)\mathrm{e}^{-x\beta\varepsilon}\,\mathrm{d}x=\frac{2}{(\beta\varepsilon)^2}+\frac{1}{\beta\varepsilon} &amp; \text{高温极限}
\end{cases}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求内能 <span class="tex-math">U</span>，并写出低温和高温极限。（6分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">U=-N\frac{\partial\ln z}{\partial\beta}=N\varepsilon\frac{\mathrm{e}^{-\beta\varepsilon}(3+\mathrm{e}^{-\beta\varepsilon})}{1-\mathrm{e}^{-2\beta\varepsilon}}</span> 低温极限 <span class="tex-math">\mathrm{e}^{-\beta\varepsilon}\ll1</span> <span class="tex-math tex-display">U=3N\varepsilon\mathrm{e}^{-\beta\varepsilon}</span> 高温极限 <span class="tex-math">\beta\varepsilon\ll1\to\mathrm{e}^{-\beta\varepsilon}\simeq1-\beta\varepsilon</span> <span class="tex-math tex-display">U=2Nk_BT</span> 解法二： <span class="tex-math tex-display">\begin{align*}
\ln z&amp;\simeq\begin{cases}
3\mathrm{e}^{-\beta\varepsilon} &amp; \text{低温极限}\\
\ln2-2\ln(\beta\varepsilon) &amp;
\end{cases}\\
U&amp;=-N\frac{\partial\ln z}{\partial\beta}\simeq\begin{cases}
3N\varepsilon\mathrm{e}^{-\beta\varepsilon} &amp; \text{低温极限}\\
2Nk_BT &amp; \text{高温极限}
\end{cases}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求低温和高温极限下的熵。（6分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S&amp;=k_B[N\ln z+\beta U]=Nk_B\Bigl[\ln(1+\mathrm{e}^{-\beta\varepsilon})-2\ln(1-\mathrm{e}^{-\beta\varepsilon})+\beta\varepsilon\mathrm{e}^{-\beta\varepsilon}\frac{(3+\mathrm{e}^{-\beta\varepsilon})}{1-\mathrm{e}^{-2\beta\varepsilon}}\Bigr]\\
&amp;=\begin{cases}
3Nk_B(\beta\varepsilon+1)\mathrm{e}^{-\beta\varepsilon}\simeq3N(\varepsilon/T)\mathrm{e}^{-\varepsilon/(k_BT)} &amp; \text{低温极限}\\[8pt]
Nk_B\Bigl[2+\ln2\Bigl(\dfrac{k_BT}{\varepsilon}\Bigr)^2\Bigr]=Nk_B\Bigl[2+\ln2+2\ln\dfrac{k_BT}{\varepsilon}\Bigr] &amp; \text{高温极限}
\end{cases}
\end{align*}</span> 解法二：结果同上</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>位于 <span class="tex-math">\mathbf{r}=(x,y,z)</span> 处、动量为 <span class="tex-math">\mathbf{p}=(p_x,p_y,p_z)</span> 的带电粒子在磁场中的能量为 <span class="tex-math tex-display">\varepsilon=\frac{(p_x-By/2)^2+(p_y+eBx/2)^2+p_z^2}{2m}-\mu B,</span> （式中第一项原文如此）其中 <span class="tex-math">m</span>、<span class="tex-math">e</span> 和 <span class="tex-math">B</span> 分别是粒子质量、电荷和磁场强度。<span class="tex-math">\mu</span> 是粒子的磁矩，可能取值为 <span class="tex-math">\pm\mu_0</span>。体积为 <span class="tex-math">V</span> 的容器里有 <span class="tex-math">N</span> 个这样的粒子，粒子之间的相互作用可以忽略，系统的温度为 <span class="tex-math">T</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求体系的自由能。（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_\mu\int\mathrm{e}^{-\beta\varepsilon}\frac{\,\mathrm{d}^3\mathbf{r}\,\mathrm{d}^3\mathbf{p}}{h^3}\\
&amp;=\sum_\mu\int\mathrm{e}^{-\beta[(p_x-eBy/2)^2+(p_y+eBx/2)^2+p_z^2]/(2m)+\beta\mu B}\frac{\,\mathrm{d}^3\mathbf{r}\,\mathrm{d}^3\mathbf{p}}{h^3}\\
&amp;=\frac{\mathrm{e}^{\beta\mu_0B}+\mathrm{e}^{-\beta\mu_0B}}{h^3}\int\,\mathrm{d}^3\mathbf{r}\int_{-\infty}^{\infty}\mathrm{e}^{-\beta(p_x-eBy/2)^2/2m}\,\mathrm{d}p_x\\
&amp;\quad\times\int_{-\infty}^{\infty}\mathrm{e}^{-\beta(p_y+eBx/2)^2/2m}\,\mathrm{d}p_y\int_{-\infty}^{\infty}\mathrm{e}^{-\beta p_z^2/2m}\,\mathrm{d}p_z\\
&amp;=2V\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}\cosh(\beta\mu_0B)
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求体系的压强。（3分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">p=Nk_BT\frac{\partial\ln z}{\partial V}=\frac{Nk_BT}{V}</span> （原卷印作 <span class="tex-math">p=Nk_BT\partial\frac{\ln z}{\partial V}=\frac{Nk_BT}{B}</span>，分母 <span class="tex-math">B</span> 被红笔圈出并订正为 <span class="tex-math">V</span>。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求该体系的能量涨落。（7分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U&amp;=-\frac{N\partial\ln z}{\partial\beta}=N\Bigl[\frac{3k_BT}{2}-\mu_0B\frac{\sinh\beta\mu_0B}{\cosh\beta\mu_0B}\Bigr]\\
\Delta U^2&amp;=N\frac{\partial^2\ln z}{\partial\beta^2}=-\frac{\partial U}{\partial\beta}\\
&amp;=N\Bigl[\frac{3k_B^2T^2}{2}+\frac{(\mu_0B)^2}{\cosh^2\beta\mu_0B}\Bigr]
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>极端相对论电子的能谱近似为 <span class="tex-math">\varepsilon(\mathbf{p})=c|\mathbf{p}|</span>，其中 <span class="tex-math">c</span> 为光速，<span class="tex-math">\mathbf{p}</span> 是电子动量。电子密度为 <span class="tex-math">n</span>，不考虑电子之间的相互作用。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求费米能 <span class="tex-math">\varepsilon_F</span>。（6分）</p>
<p><strong>【解答】</strong> 单位体积里的态密度 <span class="tex-math tex-display">\begin{align*}
\Omega(\varepsilon)&amp;=2\int\delta(\varepsilon-cp)\frac{\,\mathrm{d}^3x\,\mathrm{d}^3p}{h^3}=\frac{8\pi V}{h^3}\int\delta(\varepsilon-cp)p^2\,\mathrm{d}p=\frac{8\pi\varepsilon^2}{h^3c^3}\\
&amp;=\frac{\varepsilon^2}{\pi^2\hbar^3c^3}\\
n&amp;=\int_0^{\varepsilon_F}\Omega(\varepsilon)\,\mathrm{d}\varepsilon=\frac{\varepsilon_F^3}{3\pi^2\hbar^3c^3}\\
\varepsilon_F&amp;=c\hbar(3\pi^2n)^{1/3}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求低温（<span class="tex-math">k_BT\ll\varepsilon_F</span>）时化学势和温度的关系，准确到温度的平方项。（7分）</p>
<p><strong>【解答】</strong> Sommerfeld 展开 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int g(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon=\int_0^{\mu}g(\varepsilon)\,\mathrm{d}\varepsilon-\int_0^{\mu}g(\varepsilon)[1-f(\varepsilon)]\,\mathrm{d}\varepsilon+\int_{\mu}^{\infty}g(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon\\
&amp;\simeq\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+\int_{\varepsilon_F}^{\mu}g(\varepsilon)\,\mathrm{d}\varepsilon+\int_0^{\infty}\frac{g(\mu+\Delta)-g(\mu-\Delta)}{\mathrm{e}^{\Delta/k_BT}+1}\,\mathrm{d}\varepsilon\\
&amp;\simeq\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+g(\varepsilon_F)(\mu-\varepsilon_F)+2g'(\varepsilon_F)(k_BT)^2\int_0^{\infty}\frac{x}{\mathrm{e}^x+1}\,\mathrm{d}x\\
&amp;=\int_0^{\varepsilon_F}g(\varepsilon)\,\mathrm{d}\varepsilon+g(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}g'(\varepsilon_F)(k_BT)^2
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
n&amp;=\int\Omega(\varepsilon)f(\varepsilon)\,\mathrm{d}\varepsilon\\
&amp;\simeq\int_0^{\varepsilon_F}\Omega\,\mathrm{d}\varepsilon+\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}\Omega'(\varepsilon_F)(k_BT)^2\\
&amp;=n+\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}\Omega'(\varepsilon_F)(k_BT)^2\\
\mu&amp;\simeq\varepsilon_F-\frac{\pi^2}{6}\frac{\Omega'_F}{\Omega_F}(k_BT)^2=\varepsilon_F-\frac{\pi^2}{3}\frac{(k_BT)^2}{\varepsilon_F}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求低温下系统的等容热容，准确到最低阶非零项。（7分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
U&amp;=\bar{E}=\int\varepsilon\Omega f\,\mathrm{d}\varepsilon\\
&amp;\simeq\int_0^{\varepsilon_F}\varepsilon\Omega\,\mathrm{d}\varepsilon+\varepsilon_F\Omega(\varepsilon_F)(\mu-\varepsilon_F)+\frac{\pi^2}{6}(\varepsilon\Omega)'\big|_{\varepsilon_F}(k_BT)^2\\
&amp;=\frac{\varepsilon_F^4}{4\pi^2\hbar^3c^3}+\frac{\pi^2}{6}\Omega(\varepsilon_F)(k_BT)^2\\
C_v&amp;=\frac{\partial U}{\partial T}=\frac{\pi^2}{3}\Omega(\varepsilon_F)k_B^2T
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>处于旋转约束势阱中的二维玻色子的有效能量为 <span class="tex-math tex-display">\varepsilon(\mathbf{r},\mathbf{p})=\mathbf{p}^2/(2m)+V(|\mathbf{r}|),</span> <span class="tex-math">V(r)</span> 是粒子感受到的有效约束势， <span class="tex-math tex-display">V(r)=\frac12m(\omega^2-\Omega^2)r^2+\frac{kr^4}{4}\text{。}</span> 其中 <span class="tex-math">\mathbf{p}</span>、<span class="tex-math">\mathbf{r}</span> 和 <span class="tex-math">m</span> 分别是原子动量、位置和质量，<span class="tex-math">k&gt;0</span> 是一个小的常数。旋转频率 <span class="tex-math">\Omega</span> 大于势阱的约束频率 <span class="tex-math">\omega</span>。在这种情况下原子主要集中在一个环上而不是势阱中心。粒子之间的相互作用很弱，可以忽略不计。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求发生玻色—爱因斯坦凝聚时体系的化学势。（5分）</p>
<p><strong>【解答】</strong> 发生 BEC 时，化学势为能量的最低点，即动能为零、势能最小。 <span class="tex-math tex-display">\begin{align*}
0&amp;=\partial_rV=m(\omega^2-\Omega^2)r+kr^3\\
r_m^2&amp;=\frac{m(\Omega^2-\omega^2)}{k}\\
\mu&amp;=E_m=V_m=V(r_m)\\
&amp;=\frac12m(\omega^2-\Omega^2)\frac{m(\Omega^2-\omega^2)}{k}+\frac{k}{4}\Bigl(\frac{m(\Omega^2-\omega^2)}{k}\Bigr)^2\\
&amp;=-\frac{m^2(\Omega^2-\omega^2)^2}{4k}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求系统的单粒子态密度。（8分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
V(r)&amp;=V_m+\frac{k}{4}(r^2-r_m^2)^2\\
g(\varepsilon)&amp;=\int\delta\bigl[\varepsilon-V_m-p^2/2m-k(r^2-r_m^2)^2/4\bigr]\frac{\,\mathrm{d}^2r\,\mathrm{d}^2p}{h^2}\\
&amp;=\frac{m(2\pi)^2}{2h^2}\int\Theta\bigl[\varepsilon-V_m-k(r^2-r_m^2)^2/4\bigr]\,\mathrm{d}r^2
\end{align*}</span> 积分区间为 <span class="tex-math">r^2&gt;0\,\&amp;\&amp;\,-2\sqrt{(\varepsilon-V_m)/k}\le r^2-r_m^2\le2\sqrt{(\varepsilon-V_m)/k}</span>， 即 <span class="tex-math">\max\bigl(r_m^2-2\sqrt{(\varepsilon-V_m)/k},\,0\bigr)\le r^2\le r_m^2+2\sqrt{(\varepsilon-V_m)/k}</span> <span class="tex-math tex-display">g(\varepsilon)=\frac{m}{2\hbar^2}\begin{cases}
4\sqrt{(\varepsilon-V_m)/k} &amp; \text{if }\varepsilon-V_m&lt;|V_m|\to\varepsilon&lt;0\\[6pt]
r_m^2+2\sqrt{(\varepsilon-V_m)/k} &amp; \text{if }\varepsilon-V_m&gt;|V_m|\to\varepsilon&gt;0
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实验上能达到的最低温度为 <span class="tex-math">T</span>，求可以发生玻色—爱因斯坦凝聚时系统最少有多少个粒子？假设 <span class="tex-math">k_BT\ll m^2(\Omega^2-\omega^2)^2/k</span>。（7分）</p>
<p><strong>【解答】</strong> 发生 BEC 时，体系处于激发态上的粒子数为 <span class="tex-math tex-display">\begin{align*}
N_{ex}&amp;=\int g(\varepsilon)\frac{1}{\mathrm{e}^{\beta(\varepsilon-\mu)}-1}\,\mathrm{d}\varepsilon\\
&amp;=\int_{V_m}^{0}\frac{2m}{\hbar^2}\frac{\sqrt{(\varepsilon-V_m)/k}}{\mathrm{e}^{\beta(\varepsilon-V_m)}-1}\,\mathrm{d}\varepsilon+\int_0^{\infty}\frac{m}{4\hbar^2}\frac{r_m^2+2\sqrt{(\varepsilon-V_m)/k}}{\mathrm{e}^{\beta(\varepsilon-V_m)}-1}\,\mathrm{d}\varepsilon\\
&amp;=\frac{2m(k_BT)^{3/2}}{\hbar^2\sqrt{k}}\int_0^{\frac{|V_m|}{k_BT}}\frac{\sqrt{x}}{\mathrm{e}^x-1}\,\mathrm{d}x+\frac{2m(k_BT)^{3/2}}{\hbar^2\sqrt{k}}\int_{\frac{|V_m|}{k_BT}}^{\infty}\frac{\cdots}{\mathrm{e}^x-1}\,\mathrm{d}x\\
&amp;\simeq\frac{2m(k_BT)^{3/2}}{\hbar^2\sqrt{k}}\int_0^{\infty}\frac{\sqrt{x}}{\mathrm{e}^x-1}\,\mathrm{d}x=\frac{2m(k_BT)^{3/2}}{\hbar^2\sqrt{k}}\Gamma(3/2)\zeta(3/2)
\end{align*}</span> 要实现 BEC 的话要求 <span class="tex-math">N&gt;N_{ex}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>考虑如下“一维冰”问题：在一个圆上等间隔地摆放 <span class="tex-math">N</span> 个氧原子。这些氧原子把圆分割成 <span class="tex-math">N</span> 个区间，每个区间里有两个氢原子。一个区间里的两个氢原子可以和该区间两端的任一氧原子结合。它们可以和同一个氧原子结合，这样形成的一个“水分子”能量为 <span class="tex-math">\varepsilon_1</span>。它们也可以和不同的氧原子结合，这样形成的一个“水分子”能量为 <span class="tex-math">\varepsilon_2\,(&gt;\varepsilon_1)</span>。每个氧原子必须且只能和两个氢原子结合；氢原子之间可以分辨，并且它们只会和所在区间两端的氧原子结合，不会跨越到其它区间和别的氧原子结合。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>不考虑其它相互作用，请写出系统可能的能量以及简并度。（6分）</p>
<p><strong>【解答】</strong> 考虑第 <span class="tex-math">1</span> 和第 <span class="tex-math">2</span> 两个氧原子之间的两个氢原子，如果它们都和第 <span class="tex-math">1</span> 个氧原子结合的话，那么第 <span class="tex-math">2</span> 个氧原子只能和 <span class="tex-math">2</span>、<span class="tex-math">3</span> 两个氧原子之间的两个氢原子结合，其它依次类推。此时系统的能量为 <span class="tex-math">N\varepsilon_1</span>。同理如果第 <span class="tex-math">1</span> 和第 <span class="tex-math">2</span> 两个氧原子之间的两个氢原子都和第 <span class="tex-math">2</span> 个氧原子结合的话，系统能量也为 <span class="tex-math">N\varepsilon_1</span>。</p>
<p>如果 <span class="tex-math">1</span>、<span class="tex-math">2</span> 两氧原子之间的两个氢原子分别和 <span class="tex-math">1</span>、<span class="tex-math">2</span> 两氧原子结合的话，其他区间的两个氢原子也只能类似的结合。此时系统的能量为 <span class="tex-math">N\varepsilon_2</span>。两个氢原子和两个氧原子的结合方式有两种，因此此时系统的简并度为 <span class="tex-math">2^N</span>。</p>
<p>因此系统可能能量为 <span class="tex-math">N\varepsilon_1</span>，简并度为 <span class="tex-math">2</span>；或者 <span class="tex-math">N\varepsilon_2</span>，简并度为 <span class="tex-math">2^N</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时系统的正则配分函数。（4分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
Z_c&amp;=\sum_s\mathrm{e}^{-\beta E_s}=\sum_E\Omega(E)\mathrm{e}^{-\beta E}=2\mathrm{e}^{-N\beta\varepsilon_1}+2^N\mathrm{e}^{-N\beta\varepsilon_2}\\
&amp;\overset{N\to\infty}{=}\begin{cases}
2\mathrm{e}^{-N\beta\varepsilon_1} &amp; \text{if }\mathrm{e}^{-\beta\varepsilon_1}&gt;2\mathrm{e}^{-\beta\varepsilon_2}\\
2^N\mathrm{e}^{-N\beta\varepsilon_2} &amp; \text{if }\mathrm{e}^{-\beta\varepsilon_1}&lt;2\mathrm{e}^{-\beta\varepsilon_2}
\end{cases}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在热力学极限下，即 <span class="tex-math">N\to\infty</span>，求每个“水分子”的平均能量和温度的关系。（5分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
F&amp;=-k_BT\ln Z_c=\begin{cases}
N\varepsilon_1 &amp; \text{if }\varepsilon_1&lt;-k_BT\ln2+\varepsilon_2\\
N\varepsilon_2-Nk_BT\ln2 &amp; \text{if }\varepsilon_1&gt;-k_BT\ln2+\varepsilon_2
\end{cases}\\
U&amp;=-\frac{\partial\ln Z_c}{\partial\beta}=\begin{cases}
N\varepsilon_1 &amp; \text{if }\varepsilon_1&lt;-k_BT\ln2+\varepsilon_2\\
N\varepsilon_2 &amp; \text{if }\varepsilon_1&gt;-k_BT\ln2+\varepsilon_2
\end{cases}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>改变温度时，这个体系能否会发生相变？如果会的话，请定出相变温度和潜热。（5分）</p>
<p><strong>【解答】</strong> 内能在 <span class="tex-math">T_c=(\varepsilon_2-\varepsilon_1)/(k_B\ln2)</span> 处突变，因此在 <span class="tex-math">T=T_c</span> 时发生相变。 <span class="tex-math tex-display">\begin{align*}
S&amp;=(U-F)/T=\begin{cases}
0 &amp; \text{if }T&lt;T_c\\
Nk_B\ln2 &amp; \text{if }T&gt;T_c
\end{cases}\\
L&amp;=T_c\Delta S=Nk_BT_c\ln2=N(\varepsilon_2-\varepsilon_1)
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
