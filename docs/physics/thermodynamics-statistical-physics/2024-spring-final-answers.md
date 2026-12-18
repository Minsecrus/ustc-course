---
title: "2024 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2024 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系： <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^{\infty}x^{p-1}e^{-x}dx=\Gamma(p) &amp;&amp;\int_0^{\infty}x^{p}e^{-x^2}dx=\frac{1}{2}\Gamma\Bigl(\frac{p+1}{2}\Bigr)\\
&amp;\int_0^{\infty}\frac{x^{p-1}}{e^x-1}dx=\Gamma(p)\zeta(p)\,; &amp;&amp;\int_0^{\infty}\frac{x^{p-1}}{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1}}\Bigr)\Gamma(p)\zeta(p)\,,\\
&amp;\int_0^{\infty}\frac{x^{p}e^{x}}{(e^x+1)^2}dx=p\int_0^{\infty}\frac{x^{p-1}}{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1}}\Bigr)\Gamma(p+1)\zeta(p)\,,
\end{align*}</span> 其中 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1)=p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1)=p!</span>；<span class="tex-math">\Gamma(1/2)=\sqrt{\pi}</span>。<span class="tex-math">\zeta(p)=\sum_{n=1}^{\infty}n^{-p}</span> 是黎曼 <span class="tex-math">\zeta</span> 函数。<span class="tex-math">\zeta(3/2)\simeq2.612</span>，<span class="tex-math">\zeta(2)=\pi^2/6</span>，<span class="tex-math">\zeta(5/2)\simeq1.3415</span>，<span class="tex-math">\zeta(3)\simeq1.202</span>，<span class="tex-math">\zeta(4)=\pi^4/90</span>，<span class="tex-math">\zeta(5)\simeq1.037</span>。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>态密度 <span class="tex-math tex-display">\begin{align*}
g(\varepsilon)&amp;=\int\delta(\varepsilon-cp)\frac{d^3pd^3r}{h^3}=\frac{4\pi V}{h^3}\int_0^{\infty}\delta(\varepsilon-cp)p^2dp\\
&amp;=\frac{4\pi V}{h^3}\frac{p^2}{c}\Big|_{p=\varepsilon/c}=\frac{4\pi V\varepsilon^2}{h^3c^3}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
z&amp;=\int_0^{\infty}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=\frac{4\pi V}{h^3c^3}\int_0^{\infty}\varepsilon^2e^{-\beta\varepsilon}d\varepsilon\\
&amp;=\frac{4\pi V(k_BT)^3}{h^3c^3}\int_0^{\infty}x^2e^{-x}dx=\frac{8\pi V(k_BT)^3}{h^3c^3}\\
U&amp;=Nk_BT^2\frac{\partial\ln z}{\partial T}=3Nk_BT\\
S&amp;=Nk_B\ln z+U/T=3Nk_BT+Nk_B\ln\Bigl[\frac{8\pi V(k_BT)^3}{h^3c^3}\Bigr]
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>热容 <span class="tex-math tex-display">C_v=\Bigl(\frac{\partial U}{\partial T}\Bigr)_{NV}=3Nk_B</span> 压强 <span class="tex-math tex-display">\begin{align*}
p&amp;=Nk_BT\frac{\partial\ln z}{\partial V}=\frac{Nk_BT}{V}\\
H&amp;=U+pV=4Nk_BT\\
C_p&amp;=\Bigl(\frac{\partial H}{\partial T}\Bigr)_{N,p}=4Nk_B
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>系统配分函数为 <span class="tex-math tex-display">Z=\prod_{i=1}^{N}\Bigl[1+e^{-\beta\varepsilon_i}\Bigr]</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
U&amp;=-\frac{\partial\ln Z}{\partial\beta}=\sum_{i=1}^{N}\frac{\varepsilon_ie^{-\beta\varepsilon_i}}{e^{-\beta\varepsilon_i}+1}=\sum_{i=1}^{N}\frac{\varepsilon_i}{e^{\beta\varepsilon_i}+1}=\frac{N\varepsilon}{e^{\beta\varepsilon}+1}\\
S&amp;=k_B[\ln Z+U/T]=k_B\sum_i\Bigl[\ln\Bigl(1+e^{-\beta\varepsilon_i}\Bigr)+\frac{\beta\varepsilon_i}{e^{\beta\varepsilon_i}+1}\Bigr]
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>热容 <span class="tex-math tex-display">\begin{align*}
C=\frac{\partial U}{\partial T}&amp;=\sum_i\frac{\varepsilon_i^2}{k_BT^2}\frac{e^{\beta\varepsilon_i}}{\bigl[e^{\beta\varepsilon_i}+1\bigr]^2}\\
&amp;=\frac{N\varepsilon^2}{k_BT^2}\frac{e^{\beta\varepsilon}}{\bigl[e^{\beta\varepsilon}+1\bigr]^2}\\
&amp;=\begin{cases}
\dfrac{N\varepsilon^2}{k_BT^2} &amp; k_BT\gg\varepsilon\\[2ex]
\dfrac{N\varepsilon^2}{k_BT^2}e^{-\varepsilon/(k_BT)} &amp; k_BT\ll\varepsilon
\end{cases}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>无序时 <span class="tex-math tex-display">\begin{align*}
C&amp;=\sum_{i=1}^{N}\frac{1}{\varepsilon_M}\int_0^{\varepsilon_M}d\varepsilon_i\frac{\varepsilon_i^2}{k_BT^2}\frac{e^{\beta\varepsilon_i}}{[e^{\beta\varepsilon_i}+1]^2}=\frac{Nk_B^2T}{\varepsilon_M}\int_0^{\varepsilon_M/(k_BT)}\frac{x^2e^x}{(e^x+1)^2}dx\\
&amp;\simeq\frac{Nk_B^2T}{\varepsilon_M}\int_0^{\infty}\frac{x^2e^x}{(e^x+1)^2}dx=\frac{N\pi^2k_B^2T}{6\varepsilon_M}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
N&amp;=\int\frac{d^2pd^2r}{h^2}=\frac{\pi A}{h^2}p_F^2\\
\varepsilon_F&amp;=\frac{p_F^2}{2m}=\frac{h^2}{2\pi mA}N\\
U&amp;=\int\varepsilon_p\frac{d^2pd^2r}{h^2}=\frac{A\pi}{mh^2}\int_0^{p_F}p^3dp=\frac{A\pi}{4mh^2}p_F^4\\
&amp;=\frac{A\pi}{4h^2}\frac{h^4N^2}{\pi^2A^2}=\frac{h^2N^2}{4m\pi^2A}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">N\le\Omega_L</span> 时，所有电子都处在 <span class="tex-math">n=0</span> 的 Landau 能级上。 <span class="tex-math tex-display">\begin{align*}
U(N,B)&amp;=N\hbar\omega_c/2=\frac{NheB}{4\pi m}\\
\Delta U(N,B)&amp;=\frac{NheB}{4\pi m}-\frac{h^2N^2}{4m\pi^2A}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当电子正好占满第 <span class="tex-math">\nu</span> 个 Landau 能级时，<span class="tex-math">N=(\nu+1)\Omega_L</span>，系统能量为 <span class="tex-math tex-display">\begin{align*}
U(N,B)&amp;=\sum_{i=0}^{\nu}(i+1/2)\hbar\omega_c\Omega_L=\Bigl[\frac{\nu(\nu+1)}{2}+\frac{\nu+1}{2}\Bigr]\frac{heB}{2m\pi}\frac{ABe}{h}\\
&amp;=\frac{(\nu+1)^2}{2}\Omega_L\hbar\omega_c=\frac{N^2}{2}\frac{\hbar\omega_c}{\Omega_L}=\frac{N^2}{2}\frac{\hbar eB/m}{ABe/h}=\frac{\hbar^2N^2}{4\pi mA}=U_0(N)\\
\Delta U(N,B)&amp;=U(N,B)-U_0(N)=0
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">N=(\nu+1)\Omega_L+\Delta N</span>，<span class="tex-math">0\le\Delta N\le\Omega_L</span> <span class="tex-math tex-display">\begin{align*}
\Delta U&amp;=\Delta N(\nu+3/2)\hbar\omega_c-\{U_0(N)-U_0[(\nu+1)\Omega_L]\}\\
&amp;=\Delta N(\nu+3/2)\hbar\omega_c-\frac{h^2}{4\pi^2mA}\Bigl[N^2-(\nu+1)^2\Omega_L^2]\\
&amp;=\Delta N(\nu+3/2)\hbar\omega_c-\frac{h^2}{4\pi^2mA}[\Delta N^2+2\Delta N(\nu+1)\Omega_L]\\
&amp;=\Delta N\Bigl[(\nu+3/2)\frac{heB}{2\pi m}-2\frac{h^2}{4\pi^2mA}(\nu+1)\frac{ABe}{h}\Bigr]-\frac{h^2\Delta N^2}{4\pi^2mA}\\
&amp;=\frac{\Delta NheB}{4\pi m}-\frac{h^2\Delta N^2}{4\pi^2mA}
\end{align*}</span> 因此 <span class="tex-math">\Delta U</span> 只和 <span class="tex-math">\Delta N</span> 有关，即 <span class="tex-math">\Delta U</span> 是 <span class="tex-math">N</span> 的周期函数。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z&amp;=\int e^{-\beta\varepsilon_p}\frac{d^3pd^3h}{h^3}=\frac{4\pi V}{h^3}\int_0^{\infty}p^2e^{-p^2/(2mk_BT)}dp\\
&amp;=\frac{4\pi V(2mk_BT)^{3/2}}{h^3}\int_0^{\infty}x^2e^{-x^2}dx=V\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>速度分布函数 <span class="tex-math tex-display">\begin{align*}
f(\mathbf{p})&amp;=\frac{N}{V}(2\pi mk_BT)^{-3/2}e^{-p^2/(2mk_BT)}\\
f(\mathbf{v})&amp;=m^3f(\mathbf{p})=\frac{N}{V}\Bigl(\frac{m}{2\pi k_BT}\Bigr)^{3/2}e^{-mv^2/(2k_BT)}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>频率展宽 <span class="tex-math tex-display">\begin{align*}
\Delta\omega^2&amp;=\frac{\int[\omega(v_x)-\omega_0]^2f(\mathbf{v})d^3vd^3r}{\int f(\mathbf{v})d^3vd^3r}\\
&amp;=\Bigl(\frac{\omega_0}{c}\Bigr)^2\frac{\int_{-\infty}^{\infty}v_x^2e^{-mv_x^2/(2k_BT)}dv_x}{\int_{-\infty}^{\infty}e^{-mv_x^2/(2k_BT)}dv_x}\\
&amp;=\frac{2k_BT}{m}\Bigl(\frac{\omega_0}{c}\Bigr)^2\frac{\int_0^{\infty}x^2e^{-x^2}dx}{\int_0^{\infty}e^{-x^2}dx}=\frac{k_BT}{m}\Bigl(\frac{\omega_0}{c}\Bigr)^2
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>巨配分函数 <span class="tex-math tex-display">\begin{align*}
\Xi&amp;=\prod_{i=1}^{N}\Bigl[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]\prod_{\mathbf{pr}}\Bigl[1+e^{-\beta(\varepsilon_p-\mu)}+e^{-2\beta(\varepsilon_p-\mu)}+\cdots\Bigr]\\
&amp;=\Bigl[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]^N\prod_{\mathbf{pr}}\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]^{-1}\\
\ln\Xi&amp;=N\ln[1+e^{-\beta(-\varepsilon-\mu)}\Bigr]-\int\frac{d^3pd^3r}{h^3}\ln\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]\\
&amp;=N\ln[1+e^{\beta(\varepsilon+\mu)}\Bigr]-\frac{4\pi V}{h^3}\int_0^{\infty}\ln\Bigl[1-e^{-\beta(\varepsilon_p-\mu)}\Bigr]p^2dp\\
&amp;=N\ln[1+e^{\beta(\varepsilon+\mu)}\Bigr]-2\pi V\Bigl(\frac{2mk_BT}{h^2}\Bigr)^{3/2}\int_0^{\infty}\ln\Bigl[1-e^{-x+\beta\mu}\Bigr]x^{1/2}dx
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>处在格点中的粒子数 <span class="tex-math">n_L</span> <span class="tex-math tex-display">\begin{align*}
N_L&amp;=-\frac{\partial\ln\Xi}{\partial(-\beta\varepsilon)}=N\frac{e^{\beta(\varepsilon+\mu)}}{e^{\beta(\varepsilon+\mu)}+1}\\
&amp;=\frac{N}{e^{-\beta(\varepsilon+\mu)}+1}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>动量为 <span class="tex-math">\mathbf{p}</span> 的粒子数为 <span class="tex-math tex-display">n_{\mathbf{p}}=-\frac{\partial\ln\Xi}{\partial(\beta\varepsilon_{\mathbf{p}})}=\frac{1}{e^{\beta(\varepsilon_p-\mu)}-1}</span> 发生玻色－爱因斯坦时，<span class="tex-math">\mu=0</span>，粒子数最小值为 <span class="tex-math tex-display">\begin{align*}
N_t=N_L+N_F&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\int\frac{d^3pd^3r}{h^3}\frac{1}{e^{\beta\varepsilon_p}-1}\\
&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{4\pi V}{h^3}\int_0^{\infty}\frac{p^2}{e^{p^2/(2mk_BT)}-1}dp\\
&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{4\pi V(2mk_BT)^{3/2}}{h^3}\int_0^{\infty}\frac{x^2}{e^{x^2}-1}dx\\
&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{2\pi V(2mk_BT)^{3/2}}{h^3}\int_0^{\infty}\frac{t^{1/2}}{e^t-1}dt\\
&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{2\pi V(2mk_BT)^{3/2}}{h^3}\Gamma(\tfrac{3}{2})\xi(\tfrac{3}{2})\\
&amp;=\frac{N}{e^{-\beta\varepsilon}+1}+\frac{V(2\pi mk_BT)^{3/2}}{h^3}\xi(\tfrac{3}{2})\\
\rho_t=\frac{N_t}{V}&amp;=\frac{N}{V}\frac{1}{e^{-\beta\varepsilon}+1}+\Bigl(\frac{2\pi mk_BT}{h^2}\Bigr)^{3/2}\xi(3/2)
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
