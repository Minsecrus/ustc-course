---
title: "1999 年硕士研究生入学考试信号与系统试卷"
---

# 1999 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1999-grad-entrance.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1999-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1999-grad-entrance/1999-grad-entrance.tex) · [🗂️ 原合集（第 7-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>本题包含五个小题，每小题 8 分，共 40 分。</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>试求如下连续时间信号 <span class="tex-math">x(t)</span> 的频谱 <span class="tex-math">X(\omega)</span>，并概画出 <span class="tex-math">X(\omega)</span> 的函数图形。 <span class="tex-math tex-display">x(t)=\begin{cases}(1-|t|)\,\mathrm{e}^{-\mathrm{j}(\pi/2)}\left[\sin 5\pi t+\mathrm{j}\cos 5\pi t\right], &amp; |t|\le 1\\ 0, &amp; |t|&gt;1\end{cases}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>已知离散时间序列 <span class="tex-math">x[n]</span> 的频谱 <span class="tex-math">X(\mathrm{e}^{\mathrm{j}\Omega})</span> 为 <span class="tex-math tex-display">X(\mathrm{e}^{\mathrm{j}\Omega})=\frac{\pi}{8}\sum_{k=-\infty}^{\infty}\frac{\sin[7k(\pi/16)]}{\sin[k(\pi/16)]}\,\mathrm{e}^{-\mathrm{j}3(\pi/8)}\,\delta\!\left(\Omega-k\frac{\pi}{8}\right)</span> 试问 <span class="tex-math">x[n]</span> 是什么信号？若是是（原文如此）能量信号，试计算其能量；若是功率受限信号，则计算其平均功率。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>试概画出如下连续时间信号 <span class="tex-math">x(t)</span> 的波形，并求其双边拉普拉斯变换及其收敛域。 <span class="tex-math tex-display">x(t)=\sum_{n=0}^{\infty}\left(1-e^{-2(t-n)}\right)\left[u(t-n)-u(t-n-1)\right]</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>试求如下 Z 变换的反 Z 变换： <span class="tex-math tex-display">X(z)=\ln\left(\frac{1-z^{-1}}{1-az^{-1}}\right),\qquad |z|&gt;1&gt;|a|</span></p>
</dd>
<dt><span>5)</span></dt>
<dd>
<div class="minipage">
<p>某连续时间 LTI 系统的 <span class="tex-math">h(t)</span> 如右图所示，试求当输入 <span class="tex-math">x(t)=\pi[\delta(t)-\pi\sin\pi t\,u(t)]</span> 时，系统的输出 <span class="tex-math">y(t)</span>，并概画出其波形。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>对于如下方程表示的连续时间因果 LTI 系统，试求： <span class="tex-math tex-display">\frac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=\int_{-\infty}^{t}e^{-2(t-\tau)}\left[\frac{\mathrm{d}^2x(\tau)}{\mathrm{d}\tau^2}+2\frac{\mathrm{d}x(\tau)}{\mathrm{d}\tau}+x(\tau)\right]\mathrm{d}\tau</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>该系统的系统函数 <span class="tex-math">H(s)</span>，并概画出其零、极点图和收敛域；（6 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试求并概画出该系统的单位冲激响应 <span class="tex-math">h(t)</span>；（4 分）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>若系统稳定，概画出其幅频响应和相频响应。它是什么滤波器？（4 分）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>以级联结构形式、用连续时间积分器、相加器和数乘器实现该系统，画出其方框图或信号流图。（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设一个连续时间能量信号 <span class="tex-math">x(t)</span>，通过单位冲激响应为 <span class="tex-math">h(t)</span> 的稳定连续时间 LTI 系统，得到输出是 <span class="tex-math">y(t)</span>。假设连续时间稳定 LTI 系统的延迟时间 <span class="tex-math">t_h</span> 定义为 <span class="tex-math">t_h=t_y-t_x</span>。其中：<span class="tex-math">t_y</span> 和 <span class="tex-math">t_x</span> 分别为该系统的输入和输出能量信号的时域分布重心，即 <span class="tex-math tex-display">t_x=\int_{-\infty}^{\infty}tx(t)\,\mathrm{d}t\Big/\int_{-\infty}^{\infty}x(t)\,\mathrm{d}t
\qquad\text{和}\qquad
t_y=\int_{-\infty}^{\infty}ty(t)\,\mathrm{d}t\Big/\int_{-\infty}^{\infty}y(t)\,\mathrm{d}t</span> 可以证明，上述定义的系统延时时间与输入信号无关，仅与系统有关。试求出用 <span class="tex-math">h(t)</span> 表示系统延时时间 <span class="tex-math">t_h</span> 的表达式。（本题 10 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>离散时间 <span class="tex-math">90^\circ</span> 移相器的频率响应 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}\Omega})</span> 在主值区间 <span class="tex-math">(-\pi,\pi)</span> 内为 <span class="tex-math tex-display">H(\mathrm{e}^{\mathrm{j}\Omega})=-\mathrm{j}\operatorname{sgn}(\Omega),\qquad -\pi&lt;\Omega&lt;\pi</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>试画出其幅频响应 <span class="tex-math">|H(\mathrm{e}^{\mathrm{j}\Omega})|</span> 和相频响应 <span class="tex-math">\varphi(\Omega)</span>；（2 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试求并概画出其单位冲激响应 <span class="tex-math">h[n]</span>，并确定该系统是否因果？是否稳定？（5 分）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>现用一个矩形加窗的 <span class="tex-math">2N+1</span> 因果数字滤波器 <span class="tex-math">h_d[n]</span> 来逼近 <span class="tex-math">90^\circ</span> 移相器，即 <span class="tex-math tex-display">h_d[n]=\begin{cases}h[n-N], &amp; 0\le n\le 2N\\ 0, &amp; n&lt;0,\ n&gt;2N\end{cases}</span> 试概画出数字滤波器的频率响应 <span class="tex-math">H_d(\mathrm{e}^{\mathrm{j}\Omega})</span>，并讨论参数 <span class="tex-math">N</span> 和窗形状对逼近的 <span class="tex-math">90^\circ</span> 移相器性能的影响。（8 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<div class="minipage">
<p>长途电信网中信号传输常有反射现象，若反射信号为 <span class="tex-math">x_c(t)</span>，经两端多次反射到接收端的信号为 <span class="tex-math tex-display">s_c(t)=\sum_{l=0}^{\infty}\alpha^{l}x_c(t-lT_0)</span> 其中：信号来回反射一次的衰减为 <span class="tex-math">\alpha</span>，延时为 <span class="tex-math">T_0</span>。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>试问从 <span class="tex-math">x_c(t)</span> 到 <span class="tex-math">s_c(t)</span> 的系统是否是的 LTI 系统，若是，试写出它的 <span class="tex-math">h(t)</span>，它因果稳定码（原文如此）？然后求出它的逆系统的单位冲激响应 <span class="tex-math">h_1(t)</span>，这个逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 <span class="tex-math">h(t)</span> 和 <span class="tex-math">h_1(t)</span> 的方框图。如果该逆系统能够实现，让接收信号 <span class="tex-math">s_c(t)</span> 通过它，就能恢复出 <span class="tex-math">x_c(t)</span>。但这个逆系统实际实现时有什么困难？（7 分）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>如果 <span class="tex-math">x_c(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的带限信号，即其频谱 <span class="tex-math">X_c(\omega)=0</span>，<span class="tex-math">|\omega|&gt;\omega_M</span>，可以用离散时间（数字）信号处理的方法，从 <span class="tex-math">s_c(t)</span> 中恢复出 <span class="tex-math">x_c(t)</span>，处理的方框图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>若已知反射延时 <span class="tex-math">T_0</span> 满足：<span class="tex-math">\pi/\omega_M&lt;T_0&lt;\pi/2\omega_M</span>，取抽样间隔 <span class="tex-math">T=T_0/2</span>。试求上图中数字滤波器的单位冲激响应 <span class="tex-math">h_d[n]</span>，写出其差分方程表示，并画出它用三种离散时间基本单元构成的系统方框图或信号流图。（8 分）</p>
</dd>
</dl>
</dd>
</dl>
<p>说明：请看清题意和题中要求，特别是要求画图的必须画出波形或函数图形。</p>
</div>
