---
title: "2021 年春季学期热力学与统计物理（A）期末试卷及参考解答"
---

# 2021 年春季学期热力学与统计物理（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2021-spring-final) / [答案](/physics/thermodynamics-statistical-physics/2021-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2021-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2021-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系和物理常数： <span class="tex-math tex-display">\begin{gather*}
\int_0^{\infty}x^2e^{-x^2}dx=\frac{\sqrt{\pi}}{4}\,;\qquad\int_0^{\infty}e^{-x^2}dx=\frac{\sqrt{\pi}}{2}\,;\\
\int x^ne^{-x}dx=-\sum_{m=0}^{n}\frac{n!x^{n-m}}{(n-m)!}e^{-x}=-[x^n+nx^{n-1}+\cdots+n(n-1)\cdots2x+n!]e^{-x};\\
\int_0^{\infty}\frac{x^{p-1}}{e^x-1}dx=\Gamma(p)\zeta(p);\qquad\int_0^{\infty}\frac{x^{p-1}}{e^x+1}dx=\Bigl(1-\frac{1}{2^{p-1}}\Bigr)\Gamma(p)\zeta(p),
\end{gather*}</span> 其中 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1)=p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1)=p!</span>；<span class="tex-math">\Gamma(1/2)=\sqrt{\pi}</span>。<span class="tex-math">\zeta(p)=\sum_{n=1}^{\infty}n^{-p}</span> 是黎曼 <span class="tex-math">\zeta</span> 函数。<span class="tex-math">\zeta(3/2)\simeq2.612</span>，<span class="tex-math">\zeta(2)=\pi^2/6</span>，<span class="tex-math">\zeta(5/2)\simeq1.3415</span>，<span class="tex-math">\zeta(3)\simeq1.202</span>，<span class="tex-math">\zeta(4)=\pi^4/90</span>。</p>
<p>Boltzmann 常数 <span class="tex-math">k_B=1.38\times10^{-23}</span> J/K；电子质量 <span class="tex-math">m_e=9.1\times10^{-31}</span> kg；光速 <span class="tex-math">c=3\times10^{8}</span> m/s。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>一高分子链可以看成是有 <span class="tex-math">N</span> 个节的链条，每个节长度可以为 <span class="tex-math">a</span> 或者 <span class="tex-math">b</span>。第 <span class="tex-math">i</span> 个节的振动可以用频率为 <span class="tex-math">\omega_i</span> 的简谐振子来描述，可能的能量为 <span class="tex-math">\varepsilon_{in}=(n_i+1/2)\hbar\omega_i</span>，<span class="tex-math">n_i=0,1,2,\cdots</span> 为振动量子数。当节的长度为 <span class="tex-math">a</span> 时 <span class="tex-math">\omega_i=\omega_a</span>，长度为 <span class="tex-math">b</span> 时 <span class="tex-math">\omega_i=\omega_b</span>，且 <span class="tex-math">\omega_a&gt;\omega_b</span>。系统温度为 <span class="tex-math">T</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的配分函数。</p>
<p><strong>【解答】</strong> 解法一：单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_{l=a,b}\sum_{n=0}^{\infty}e^{-\beta(n+1/2)\hbar\omega_l}=\frac{e^{-\beta\hbar\omega_a/2}}{1-e^{-\beta\hbar\omega_a}}+\frac{e^{-\beta\hbar\omega_b/2}}{1-e^{-\beta\hbar\omega_b}}\\
&amp;=z_a+z_b
\end{align*}</span> 系统配分函数 <span class="tex-math">Z=z^N</span>。</p>
<p>解法二： <span class="tex-math tex-display">\begin{align*}
Z&amp;=\sum_{\{l_in_i\}}e^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i}}=\sum_{\{l_i\}}\prod_i\sum_{n_i=0}^{\infty}e^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i}}\\
&amp;=\sum_{\{l_i\}}\prod_i\frac{e^{-\beta\hbar\omega_{l_i}/2}}{1+e^{-\beta\hbar\omega_{l_i}}}\\
&amp;=\sum_{N_a=1}^{N}C_N^{N_a}z_a^{N_a}z_b^{N_b}=(z_a+z_b)^N
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求此高分子链的平均长度 <span class="tex-math">L</span> 和能量，并写出低温和高温极限。</p>
<p><strong>【解答】</strong> 处于长度为 <span class="tex-math">l</span>，量子数为 <span class="tex-math">n</span> 的节的个数为 <span class="tex-math tex-display">\begin{align*}
f_{ln}&amp;=\frac{N}{z}e^{-\beta\hbar(n+1/2)\omega_l}\\
N_l&amp;=\sum_nf_{ln}=\frac{N}{z}z_l=N\frac{z_l}{z_a+z_b}\\
L&amp;=\sum_{l=a,b}N_ll=N\frac{z_aa+z_bb}{z_a+z_b}
\end{align*}</span> 解法二： <span class="tex-math tex-display">\begin{align*}
\overline{N_a}&amp;=\frac{1}{Z}\sum_{\{l_in_i\}}N_ae^{-\beta\sum_i(n_i+1/2)\hbar\omega_{l_i}}\\
&amp;=\frac{1}{Z}\sum_{N_a}N_aC_N^{N_a}z_a^{N_a}z_b^{N_b}=\frac{1}{Z}\sum_{N_a}C_N^{N_a}z_a\frac{\partial z_a^{N_a}z_b^{N_b}}{\partial z_a}=\frac{z_a}{Z}\frac{\partial Z}{\partial z_a}\\
&amp;=\frac{\partial\ln Z}{\partial\ln z_a}=\frac{N}{Z}z_a=N\frac{z_a}{z_a+z_b}\\
\overline{L}&amp;=\overline{N_aa+N_bb}=\overline{N_aa+(N-N_a)b}=\overline{N_a}a+(N-\overline{N_a})b=N\frac{z_aa+z_bb}{z_a+z_b}
\end{align*}</span> 高温下，<span class="tex-math">\beta\hbar\omega_l\ll1</span>， <span class="tex-math tex-display">\begin{align*}
z_l&amp;=\frac{e^{-\beta\hbar\omega_l/2}}{1-e^{-\beta\hbar\omega_l}}\simeq\frac{1}{\beta\hbar\omega_l}=\frac{k_BT}{\hbar\omega_a}\\
L&amp;=N\frac{\frac{ak_BT}{\hbar\omega_a}+\frac{bk_bT}{\hbar\omega_b}}{\frac{k_BT}{\hbar\omega_a}+\frac{k_BT}{\hbar\omega_b}}=N\frac{a\omega_b+b\omega_a}{\omega_a+\omega_b}
\end{align*}</span> 低温下，<span class="tex-math">\beta\hbar\omega_a\gg\beta\hbar\omega_b</span>， <span class="tex-math tex-display">\begin{align*}
z_l&amp;=\frac{e^{-\beta\hbar\omega_l/2}}{1-e^{-\beta\hbar\omega_l}}\simeq e^{-\beta\hbar\omega_l/2}\\
L&amp;\simeq N\frac{ae^{-\beta\hbar\omega_a/2}+be^{-\beta\hbar\omega_b/2}}{ae^{-\beta\hbar\omega_a/2}+be^{-\beta\hbar\omega_b/2}}\simeq Nb
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求长度的涨落。</p>
<p><strong>【解答】</strong> 涨落 <span class="tex-math tex-display">\begin{align*}
L&amp;=N_aa+N_bb=N_aa+(N-N_a)b=Nb+N_a(a-b)\\
\overline{L}&amp;=Nb+\overline{N_a}(a-b)\\
\overline{L}^2&amp;=N^2b^2+2N\overline{N_a}(a-b)b+\overline{N_a}^2(a-b)^2\\
\overline{L^2}&amp;=\overline{[Nb+N_a(a-b)]^2}=\overline{N^2b^2+2NN_a(a-b)b+N_a^2(a-b)^2}\\
&amp;=N^2b^2+2N\overline{N_a}(a-b)b+\overline{N_a}^2(a-b)^2\\
\overline{\Delta L^2}&amp;=\overline{L^2}-\overline{L}^2=(\overline{N_a^2}-\overline{N_a}^2)(a-b)^2=\overline{\Delta N_a^2}(a-b)^2\\
\overline{N_a^2}&amp;=\frac{1}{Z}\frac{1}{Z}\sum_{N_a}N_a^2C_N^{N_a}z_a^{N_a}z_b^{N_b}=\frac{1}{Z}\Bigl(z_a\frac{\partial}{\partial z_a}\Bigr)^2Z=\frac{1}{Z}\frac{\partial^2Z}{\partial(\ln z_a)^2}\\
&amp;=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}+\Bigl(\frac{\partial\ln Z}{\partial\ln z_a}\Bigr)^2=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}+\overline{N_a}^2\\
\overline{\Delta N_a^2}&amp;=\frac{\partial^2\ln Z}{\partial(\ln z_a)^2}=z_a\frac{\partial}{\partial z_a}\frac{Nz_a}{z_a+z_b}\\
&amp;=N\Bigl(\frac{z_a}{z_a+z_b}-\frac{z_a^2}{(z_a+z_b)^2}\Bigr)=N\frac{z_az_b}{(z_a+z_b)^2}\\
\overline{\Delta L^2}&amp;=N\frac{z_az_b(a-b)^2}{(z_a+z_b)^2}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>利用下面模型理解磁陷阱蒸发降温：有 <span class="tex-math">N</span> 个质量为 <span class="tex-math">m</span> 的粒子被约束在二维磁陷阱里，位于 <span class="tex-math">\mathbf{r}=(x,y)</span>，动量为 <span class="tex-math">\mathbf{p}=(p_x,p_y)</span> 的粒子能量为 <span class="tex-math tex-display">\varepsilon(\mathbf{r},\mathbf{p})=\frac{\mathbf{p}^2}{2m}+\frac{1}{2}m\omega^2\mathbf{r}^2,</span> 其中 <span class="tex-math">\omega</span> 表征磁场约束强度。不考虑相互作用和全同性。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求单粒子的态密度。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
g(\varepsilon)&amp;=\int\delta(\varepsilon-\frac{p^2}{2m}-\frac{1}{2}m\omega^2r^2)\frac{d^2rd^2p}{h^2}\\
&amp;=\frac{(2\pi)^2}{h^2}\int_0^{\infty}rdr\int_0^{\infty}\delta(\varepsilon-\frac{p^2}{2m}-\frac{1}{2}m\omega^2r^2)pdp\\
&amp;=\frac{m(2\pi)^2}{h^2}\int_0^{\infty}\Theta(\varepsilon-\frac{1}{2}m\omega^2r^2)rdr\\
&amp;=\frac{\varepsilon}{(\hbar\omega)^2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>系统原来的温度为 <span class="tex-math">T</span>，把磁陷阱约束减低，假设能量大于 <span class="tex-math">\varepsilon_m</span> 的粒子脱离陷阱，其余粒子仍然留在陷阱里。求剩余的粒子数 <span class="tex-math">N'</span>。</p>
<p><strong>【解答】</strong> 单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z&amp;=\int_0^{\infty}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=\frac{1}{(\hbar\omega)^2}\int_0^{\infty}\varepsilon e^{-\beta\varepsilon}d\varepsilon=\frac{1}{(\hbar\omega\beta)^2}\int_0^{\infty}xe^{-x}dx\\
&amp;=\frac{1}{(\beta\hbar\omega)^2}=\Bigl(\frac{k_BT}{\hbar\omega}\Bigr)^2
\end{align*}</span> 能量小于 <span class="tex-math">\varepsilon_m</span> 的粒子数为 <span class="tex-math tex-display">\begin{align*}
N'&amp;=\frac{N}{z}\int_0^{\varepsilon_m}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=N(\beta\hbar\omega)^2\int_0^{\varepsilon_m}\frac{\varepsilon}{(\hbar\omega)^2}e^{-\beta\varepsilon}d\varepsilon\\
&amp;=N\int_0^{\beta\varepsilon_m}xe^{-x}dx=N(-1-x)e^{-x}\big|_0^{\beta\varepsilon_m}\\
&amp;=N[1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m}]
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>恢复磁陷阱约束强度，剩余粒子重新达到平衡。假设恢复平衡过程系统总能量保持不变，求此时温度。</p>
<p><strong>【解答】</strong> 剩余粒子能量为 <span class="tex-math tex-display">\begin{align*}
U_r&amp;=\int_0^{\varepsilon_m}\varepsilon\frac{N}{z}g(\varepsilon)e^{-\beta\varepsilon}d\varepsilon=N(\beta\hbar\omega)^2\int_0^{\varepsilon_m}\frac{\varepsilon^2}{(\hbar\omega)^2}e^{-\beta\varepsilon}d\varepsilon\\
&amp;=\frac{N}{\beta}\int_0^{-\beta\varepsilon_m}x^2e^{-x}dx=Nk_BT(-x^2-2x-2)e^{-x}\big|_0^{\beta\varepsilon_m}\\
&amp;=Nk_BT\bigl\{2-[2+2\beta\varepsilon_m+(\beta\varepsilon_m)^2]e^{-\beta\varepsilon_m}\bigr\}
\end{align*}</span> 粒子数为 <span class="tex-math">N'</span>，温度为 <span class="tex-math">T'</span> 时系统能量为 <span class="tex-math tex-display">\begin{align*}
U'&amp;=\int_0^{\infty}\varepsilon\frac{N'}{z'}g(\varepsilon)e^{-\beta'\varepsilon}d\varepsilon=N'(\beta'\hbar\omega)^2\int_0^{\infty}\frac{\varepsilon^2}{(\hbar\omega)^2}e^{-\beta'\varepsilon}d\varepsilon\\
&amp;=\frac{N'}{\beta'}\int_0^{\infty}x^2e^{-x}dx=2N'k_BT'
\end{align*}</span> 平衡后 <span class="tex-math">U_r=U'</span>，因此 <span class="tex-math tex-display">\begin{align*}
T'&amp;=\frac{U_r}{2N'k_B}=\frac{Nk_BT\bigl\{2-[2+2\beta\varepsilon_m+(\beta\varepsilon_m)^2]e^{-\beta\varepsilon_m}\bigr\}}{2Nk_B[1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m}]}\\
&amp;=T\frac{1-[1+\beta\varepsilon_m+(\beta\varepsilon_m)^2/2]e^{-\beta\varepsilon_m}}{1-(1+\beta\varepsilon_m)e^{-\beta\varepsilon_m}}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由于相对论效应，物质和能量可以互相转换，因此在高温时需要考虑粒子和反粒子对的产生和湮灭。以电子和正电子为例，考虑相对论效应后，电子数 <span class="tex-math">N_e</span> 和正电子数 <span class="tex-math">N_p</span> 都不是确定的量，但是总电荷是确定的，即 <span class="tex-math">Q=-e(N_e-N_p)</span> 是常数，其中 <span class="tex-math">-e</span> 为电子电荷。正负电子都是自旋为 <span class="tex-math">1/2</span> 的费米子。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设正负电子单粒子能级为 <span class="tex-math">\varepsilon_l^i</span>，相应的简并度为 <span class="tex-math">\omega_l^i</span>，其中 <span class="tex-math">l</span> 为能级指标，<span class="tex-math">i=e,p</span> 分别代表电子和正电子。不考虑相互作用，求总能量为 <span class="tex-math">E</span>，电荷数为 <span class="tex-math">Q</span> 时正负电子的最可几分布函数。</p>
<p><strong>【解答】</strong> 分布为 <span class="tex-math">\{a_l^i\}</span>，对应的微观态数 <span class="tex-math">\Omega(\{a_l^i\})</span>， <span class="tex-math tex-display">\begin{align*}
\Omega(\{a_l^i\})&amp;=\prod_l\gamma(a_l^e,\omega_l^e)\gamma(a_l^p,\omega_l^p)=\prod_lC_{\omega_l^e}^{a_l^e}C_{\omega_l^p}^{a_l^p}\\
&amp;=\prod_l\frac{\omega_l^e!}{a_l^e!(\omega_l^e-a_l^e)!}\frac{\omega_l^p!}{a_l^p!(\omega_l^p-a_l^p)!}\\
\ln\Omega&amp;=\sum_l\Bigl[\ln\frac{\omega_l^e!}{a_l^e!(\omega_l^e-a_l^e)!}+\ln\frac{\omega_l^p!}{a_l^p!(\omega_l^p-a_l^p)!}\Bigr]\\
&amp;=\sum_l[\omega_l^e\ln\omega_l^e-a_l^e\ln a_l^e-(\omega_l^e-a_l^e)\ln(\omega_l^e-a_l^e)\\
&amp;\qquad+\omega_l^p\ln\omega_l^p-a_l^p\ln a_l^p-(\omega_l^p-a_l^p)\ln(\omega_l^p-a_l^p)]
\end{align*}</span> 约束条件：<span class="tex-math">E=\sum_l(a_l^e\varepsilon_l^e+a_l^p\varepsilon_l^p)</span> 以及 <span class="tex-math">N=-Q/e=\sum_l(a_l^e-a_l^p)</span>，<br />
最可几分布条件为：<span class="tex-math">0=\delta\ln\Omega-\beta\delta E-\alpha\delta N</span> <span class="tex-math tex-display">\begin{align*}
0&amp;=\sum_l[\delta a_l^e(\ln\frac{\omega_l^e-a_l^e}{a_l^e}-\beta\varepsilon_l^e-\alpha)+\delta a_l^p(\ln\frac{\omega_l^p-a_l^p}{a_l^p}-\beta\varepsilon_l^p+\alpha)]\\
a_l^e&amp;=\frac{\omega_l^e}{e^{\beta\varepsilon_l^e+\alpha}+1}=\frac{\omega_l^e}{e^{\beta(\varepsilon_l^e-\mu)}+1}\\
a_l^p&amp;=\frac{\omega_l^e}{e^{\beta\varepsilon_l^e-\alpha}+1}=\frac{\omega_l^p}{e^{\beta(\varepsilon_l^p+\mu)}+1}
\end{align*}</span> 其中参数 <span class="tex-math">\beta=1/(k_BT)</span>，<span class="tex-math">\alpha=-\beta\mu</span> 由两个约束条件确定。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>动量为 <span class="tex-math">\mathbf{p}</span> 的正负电子的能量都是 <span class="tex-math">\varepsilon(\mathbf{p})=\sqrt{m_e^2c^4+c^2\mathbf{p}^2}\simeq m_ec^2+\frac{\mathbf{p}^2}{2m_e}</span>，其中 <span class="tex-math">m_e</span> 为电子质量。在 <span class="tex-math">T=0</span> K 时，体积为 <span class="tex-math">V</span> 里的电荷 <span class="tex-math">Q=-eN</span>（<span class="tex-math">N&gt;0</span>），求此时电子的化学势 <span class="tex-math">\mu_e</span>。</p>
<p><strong>【解答】</strong> 温度为零时，费米函数要么为一要么为零。因为总电荷数为负，因此电子数一定不为零，所以 <span class="tex-math">\mu=\mu_e&gt;0</span>。由此正电子数目 <span class="tex-math">N_p=0</span>，<span class="tex-math">N_e=-Q/e+N_p=N</span>， <span class="tex-math tex-display">\begin{align*}
N&amp;=2\int\frac{d^3pd^3r}{h^3}\Theta[\mu_e-\varepsilon(\mathbf{p})]=\frac{8\pi V}{h^3}\int_0^{\infty}\Theta[\mu_e-m_ec^2-p^2/(2m_e)]p^2dp\\
&amp;=\frac{8\pi V}{3h^3}[2m_e(\mu_e-m_ec^2)]^{3/2}\\
\mu_e&amp;=m_ec^2+\frac{1}{2m_e}\Bigl(\frac{3h^3N}{8\pi V}\Bigr)^{2/3}=m_ec^2+\varepsilon_F
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>同第 2 小题，求低温下（<span class="tex-math">k_BT\ll m_ec^2</span>）正电子数密度。</p>
<p><strong>【解答】</strong> 低温下化学势 <span class="tex-math">\mu\simeq\mu_e</span>，正电子粒子数为 <span class="tex-math tex-display">\begin{align*}
N_p&amp;=2\int\frac{d^3pd^3r}{h^3}\frac{1}{e^{[\mu_e+\varepsilon(\mathbf{p})]/(k_BT)}+1}\simeq2\int\frac{d^3pd^3r}{h^3}e^{-[\mu_e+\varepsilon(p)]/(k_BT)}\\
&amp;=\frac{8\pi V}{h^3}\int_0^{\infty}dp\,p^2\exp\Bigl\{-\frac{m_ec^2+\varepsilon_F+m_ec^2+p^2/(2m_e)}{k_BT}\Bigr\}\\
&amp;=\frac{8\pi V}{h^3}e^{-(2m_ec^2+\varepsilon_F)/(k_BT)}(2m_ek_BT)^{3/2}\int_0^{\infty}x^2e^{-x^2}dx\\
&amp;=2V\Bigl(\frac{2\pi m_ek_BT}{h^3}\Bigr)^{3/2}e^{-(2m_ec^2+\varepsilon_F)/(k_BT)}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在日常环境下，是否需要考虑正电子对系统的贡献？</p>
<p><strong>【解答】</strong> 日常生活里温度 <span class="tex-math">k_BT\ll m_ec^2</span>，正电子密度太小，因此可以不考虑正电子的影响。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>在半径为 <span class="tex-math">R</span> 里的纳米环中心加上磁通量为 <span class="tex-math">\Phi</span> 的磁场。电子在此纳米环里的本征态由角动量量子数 <span class="tex-math">l</span> 描述，本征能量为 <span class="tex-math tex-display">E_l=\frac{\hbar^2(l+\Phi/\Phi_0)^2}{2m^*R^2},\quad l=0,\pm1,\pm2,\cdots,</span> 其中 <span class="tex-math">\Phi_0=h/e</span> 为量子磁通，<span class="tex-math">m^*</span> 为电子有效质量。环中电子数比较少，可以不考虑全同性。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请写出单粒子配分函数。</p>
<p><strong>【解答】</strong> 单粒子配分函数 <span class="tex-math tex-display">\begin{align*}
z(\Phi)&amp;=\sum_{l=-\infty}^{\infty}e^{-\beta\varepsilon_l}=\sum_{l=-\infty}^{\infty}e^{-\frac{\beta\hbar^2}{2m^*R^2}(l+\Phi/\Phi_0)^2}\\
&amp;=\sum_{l=-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}\qquad\qquad\Theta=\hbar^2/(2m^*R^2k_B)
\end{align*}</span> 容易证明对任意整数 <span class="tex-math">n</span>，<span class="tex-math">z(\Phi+n\Phi_0)=z(\Phi)</span>， <span class="tex-math tex-display">\begin{align*}
z(\Phi+n\Phi_0)&amp;=\sum_{l=-\infty}^{\infty}e^{-[l+(\Phi+n\Phi_0)/\Phi_0]^2\Theta/T}=\sum_{l=-\infty}^{\infty}e^{-[(l+n)+\Phi/\Phi_0]^2\Theta/T}\\
&amp;\xRightarrow{l'=l+n}\sum_{l'=-\infty}^{\infty}e^{-(l'+\Phi/\Phi_0)^2\Theta/T}=z(\Phi)
\end{align*}</span> 即 <span class="tex-math">z(\Phi)</span> 是 <span class="tex-math">\Phi</span> 的周期函数，周期为 <span class="tex-math">\Phi_0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求每个电子的平均能量 <span class="tex-math">u</span>，并证明它是磁通 <span class="tex-math">\Phi</span> 的周期函数。</p>
<p><strong>【解答】</strong> 每个粒子的平均能量 <span class="tex-math tex-display">u(\Phi)=-\frac{\partial\ln z}{\partial\beta}=k_BT^2\frac{\partial\ln z}{\partial T}=\frac{2k_B\Theta}{z}\sum_{l=-\infty}^{\infty}(l+\Phi/\Phi_0)^2e^{-(l+\Phi/\Phi_0)^2\Theta/T}</span> 同上题可以证明 <span class="tex-math">u(\Phi+n\Phi_0)=u(\Phi)</span> 是以 <span class="tex-math">\Phi_0</span> 为周期的函数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>每个电子对电流 <span class="tex-math">j</span> 的贡献为 <span class="tex-math">2\pi R\frac{\partial u}{\partial\Phi}</span>，求低温和高温极限下电流和磁通的关系，并大体画出 <span class="tex-math">\Phi</span>–<span class="tex-math">j</span> 曲线。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">z</span>，<span class="tex-math">u</span> 是 <span class="tex-math">\Phi</span> 的周期函数，<span class="tex-math">j=2\pi R\partial u/\partial\Phi</span> 也是 <span class="tex-math">\Phi</span> 的周期函数．假设 <span class="tex-math">-\Phi_0/2&lt;\Phi&lt;\Phi_0/2</span>，在此条件下，本征能量最小的态是 <span class="tex-math">l=0</span>。因此低温下， <span class="tex-math tex-display">\begin{align*}
z&amp;=e^{-(\Phi/\Phi_0)^2\Theta/T}+e^{-(\Phi/\Phi_0+1)^2\Theta/T}+e^{-(\Phi/\Phi_0-1)^2\Theta/T}+\cdots\\
&amp;\simeq e^{-(\Phi/\Phi_0)^2\Theta/T}\\
u&amp;=\frac{k_BT^2}{z}\frac{\partial z}{\partial T}\simeq\frac{k_B\Theta}{e^{-(\Phi/\Phi_0)^2\Theta/T}}\Bigl(\frac{\Phi}{\Phi_0}\Bigr)^2e^{-(\Phi/\Phi_0)^2\Theta/T}\\
&amp;=k_B\Theta\Bigl(\frac{\Phi}{\Phi_0}\Bigr)^2\\
j&amp;=2\pi R\frac{\partial u}{\partial\Phi}=2\pi R=\frac{4\pi Rk_B\Theta}{\Phi_0^2}\Phi
\end{align*}</span> 高温下， <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_{l=-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}\simeq\int_{-\infty}^{\infty}e^{-(l+\Phi/\Phi_0)^2\Theta/T}dl\\
&amp;=\sqrt{\frac{T}{\Theta}}\int_{-\infty}^{\infty}e^{-x^2}dx=\frac{1}{2}\sqrt{\frac{T\pi}{\Theta}}\\
u&amp;=k_BT^2\frac{\partial\ln z}{\partial T}=\frac{k_BT}{2}\\
j&amp;=2\pi R\frac{\partial u}{\partial\Phi}=0
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>研究铁磁系统时常常利用自旋波理论：假设 <span class="tex-math">T=0</span> K 时，系统具有完全的铁磁序，所有粒子自旋都指向同一个方向，例如 <span class="tex-math">z</span> 轴。对磁有序的偏离可以用元激发磁振子（magnon）来描述。磁振子可以看成是自旋为零的玻色子，并且其粒子数不守恒，化学势为零。没有外磁场时，低能下磁振子的色散关系为 <span class="tex-math tex-display">\varepsilon(\mathbf{p})=\alpha\mathbf{p}^2,</span> 其中 <span class="tex-math">\mathbf{p}</span> 为动量，<span class="tex-math">\alpha&gt;0</span> 为常数。系统的磁矩大小可以表示成 <span class="tex-math tex-display">M=M_0-\gamma n,</span> 其中 <span class="tex-math">M_0</span> 是最大磁矩，<span class="tex-math">n</span> 为磁振子密度，<span class="tex-math">\gamma</span> 为常数。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求低温下三维铁磁系统磁矩和温度的关系。</p>
<p><strong>【解答】</strong> 磁振子密度为 <span class="tex-math tex-display">\begin{align*}
n&amp;=\int\frac{1}{e^{\beta\varepsilon(\mathbf{p})}-1}\frac{d^3p}{h^3}=\frac{4\pi}{h^3}\int_0^{\infty}\frac{1}{e^{\beta\alpha p^2}-1}p^2dp\\
&amp;=\frac{2\pi}{h^3(\alpha\beta)^{3/2}}\int_0^{\infty}\frac{\sqrt{x}}{e^x-1}dx=\frac{2\pi}{h^3(\alpha\beta)^{3/2}}\Gamma(3/2)\zeta(3/2)\\
&amp;=\zeta(3/2)\Bigl(\frac{\pi k_BT}{\alpha h^2}\Bigr)^{3/2}\\
M&amp;=M_0-\zeta(3/2)\Bigl(\frac{\pi k_BT}{\alpha h^2}\Bigr)^{3/2}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用这种方法得到的磁矩小于零时意味着系统的自发磁矩消失，变为顺磁相，系统不再有长程序。求三维铁磁系统的相变温度。</p>
<p><strong>【解答】</strong> 相变温度大约在 <span class="tex-math">M=0</span> 处，即 <span class="tex-math tex-display">T_c=\frac{\alpha h^2}{\pi k_B}\Bigl(\frac{M_0}{\gamma\zeta(3/2)}\Bigr)^{2/3}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明在自旋波理论下，有限温度下二维系统没有铁磁长程序。</p>
<p><strong>【解答】</strong> 二维情况下 <span class="tex-math tex-display">\begin{align*}
n&amp;=\int\frac{1}{e^{\beta\varepsilon(\mathbf{p})}-1}\frac{d^2p}{h^2}=\frac{2\pi}{h^2}\int_0^{\infty}\frac{1}{e^{\beta\alpha p^2}-1}pdp\\
&amp;=\frac{\pi}{\alpha\beta h^2}\int_0^{\infty}\frac{dx}{e^x-1}=\frac{\pi k_BT}{\alpha h^2}\int_0^{\infty}\frac{dx}{e^x-1}
\end{align*}</span> 被积函数在 <span class="tex-math">x\to0</span> 时为 <span class="tex-math">\frac{1}{x}</span>，因此积分发散．因此只要在温度不为零时，都有 <span class="tex-math">n\to\infty</span>，因此得到的 <span class="tex-math">M&lt;0</span>，由此在自旋波理论下，二维系统没有长程序。</p>
</dd>
</dl>
</dd>
</dl>
</div>
