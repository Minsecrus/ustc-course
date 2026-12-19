---
title: "2004 年硕士研究生入学考试信号与系统试卷及参考解答"
---

# 2004 年硕士研究生入学考试信号与系统试卷及参考解答

<div class="exam-links">

[试题](/cs/signals-and-systems/2004-grad-entrance) / [答案](/cs/signals-and-systems/2004-grad-entrance-answers) / **试题+答案** · [下载 PDF（168 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2004-grad-entrance/2004-grad-entrance.tex)

</div>

## 一、试求下列两小题：（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知单位<strong>阶跃</strong>响应为 <span class="tex-math">s(t)=tu(t)-2(t-T)u(t-T)+(t-2T)u(t-2T)</span> 的连续时间 LTI 系统，试求并<strong>概画</strong>出输入为 <span class="tex-math">x(t)=(\pi/T)\sin(2\pi t/T)u(t)</span> 的输出 <span class="tex-math">y(t)</span>。（15 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
y(t)&amp;=x(t)*h(t)=\Big[\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\Big]*\frac{\mathrm{d}}{\mathrm{d}t}h(t) \qquad\text{（4分）}\\
h(t)&amp;=\frac{\mathrm{d}}{\mathrm{d}t}s(t)=u(t)-2u(t-T)+u(t-2T) \qquad\text{（2分）}\\
\frac{\mathrm{d}}{\mathrm{d}t}h(t)&amp;=\delta(t)-2\delta(t-T)+\delta(t-2T) \qquad\text{（1分）}
\end{align*}</span> 令 <span class="tex-math tex-display">\begin{align*}
y_0(t)&amp;=\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau=\int_{-\infty}^{t}\frac{\pi}{T}\sin\Big(\frac{2\pi\tau}{T}\Big)u(\tau)\,\mathrm{d}\tau=\Big[\int_{0}^{t}\frac{\pi}{T}\sin\Big(\frac{2\pi\tau}{T}\Big)\,\mathrm{d}\tau\Big]u(t)\\
&amp;=\frac{1}{2}\Big[1-\cos\Big(\frac{2\pi t}{T}\Big)\Big]u(t) \tag*{（4分）}
\end{align*}</span> <span class="tex-math">y_0(t)</span> 的波形如下图 (a) 所示，因此 <span class="tex-math tex-display">\begin{align*}
y(t)&amp;=y_0(t)*\big[\delta(t)-2\delta(t-T)+\delta(t-2T)\big]\\
&amp;=y_0(t)-2y_0(t-T)+y_0(t-2T) \tag*{（2分）}
\end{align*}</span> 它的波形如下图 (b) 所示。（2分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用<strong>递推算法</strong>求如下差分方程表示的离散时间因果 LTI 系统的单位冲激响应 <span class="tex-math">h[n]</span>，<strong>至少计算前 4 个序列值</strong>。（10 分） <span class="tex-math tex-display">y[n]+\frac{1}{2}y[n-1]-\frac{1}{2}y[n-1]=\sum_{k=0}^{\infty}x[n-k]</span> <span class="exam-errata">（勘误：左侧第三项原文作 <span class="tex-math">-\frac{1}{2}y[n-1]</span>，据解答应为 <span class="tex-math">-\frac{1}{2}y[n-2]</span>）</span></p>
<p><strong>【解答】</strong> 当输入 <span class="tex-math">x[n]=\delta[n]</span> 时，原方程的右边为 <span class="tex-math">\displaystyle\sum_{k=0}^{\infty}\delta[n-k]=u[n]</span>，因此系统的单位冲激响应 <span class="tex-math">h[n]</span> 满足的差分方程为： <span class="tex-math tex-display">h[n]+0.5h[n-1]-0.5h[n-2]=u[n]. \tag*{（3分）}</span> 由于系统为因果 LTI 系统，故有 <span class="tex-math">h[n]=0</span>，<span class="tex-math">n&lt;0</span>，只要用后推方程逐推出 <span class="tex-math">h[n]</span>，<span class="tex-math">n\ge 0</span> 的各个序列值，后推方程为 <span class="tex-math tex-display">h[n]=u[n]-0.5h[n-1]+0.5h[n-2] \tag*{（3分）}</span> <span class="tex-math tex-display">\left.\begin{aligned}
&amp;\text{当}\ n=0 \text{ 时，}&amp; h[0]&amp;=u[0]-0.5h[-1]+0.5h[-2]=1\\
&amp;n=1 \text{ 时，}&amp; h[1]&amp;=u[1]-0.5h[0]+0.5h[-1]=0.5\\
&amp;n=2 \text{ 时，}&amp; h[2]&amp;=u[2]-0.5h[1]+0.5h[0]=1.25\\
&amp;n=3 \text{ 时，}&amp; h[3]&amp;=u[3]-0.5h[2]+0.5h[1]=0.625\\
&amp;n=4 \text{ 时，}&amp; h[4]&amp;=u[4]-0.5h[3]+0.5h[2]=1.3125\\
&amp;\quad\vdots &amp; &amp;\quad\vdots
\end{aligned}\right\}\text{（4分）}</span></p>
</dd>
</dl>
</div>

## 二、试求下列各小题：（每小题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知单位冲激响应为 <span class="tex-math">h(t)=\dfrac{\sin[\omega_0(t-1)]\sin[2\omega_0(t-1)]}{\pi^2(t-1)^2}</span> 的连续时间 LTI 系统，试求它的频率响应 <span class="tex-math">H(\omega)</span>，并<strong>概画</strong>出幅频响应 <span class="tex-math">|H(\omega)|</span> 和相频响应 <span class="tex-math">\varphi(\omega)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">h(t)=h_0(t-1),\qquad h_0(t)=\frac{\sin\omega_0 t}{\pi t}\cdot\frac{\sin 2\omega_0 t}{\pi t} \tag*{（2分）}</span> <span class="tex-math">H(\omega)=H_0(\omega)\mathrm{e}^{-\mathrm{j}\omega}</span>，利用频域卷积性质，可求得 <span class="tex-math">h_0(t)</span> 的傅里叶变换，即 <span class="tex-math">H_0(\omega)=\dfrac{1}{2\pi}H_1(\omega)*H_2(\omega)</span>，其中 <span class="tex-math tex-display">H_1(\omega)=\mathscr{F}\Big\{\frac{\sin\omega_0 t}{\pi t}\Big\}=\begin{cases}1, &amp; |\omega|&lt;\omega_0\\ 0, &amp; |\omega|&gt;\omega_0\end{cases},\qquad
H_2(\omega)=\mathscr{F}\Big\{\frac{\sin 2\omega_0 t}{\pi t}\Big\}=\begin{cases}1, &amp; |\omega|&lt;2\omega_0\\ 0, &amp; |\omega|&gt;2\omega_0\end{cases}</span> 它们分别为截止频率为 <span class="tex-math">\omega_0</span> 和 <span class="tex-math">2\omega_0</span> 的理想低通滤波器，分别如下图所示。（6分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></p>
</div>
<p>利用图解法求卷积，可以求得 <span class="tex-math tex-display">H_0(\omega)=\begin{cases}
(\omega+3\omega_0)/2\pi, &amp; -3\omega_0\le\omega\le-\omega_0\\
\omega_0/\pi, &amp; |\omega|&lt;\omega_0\\
(3\omega_0-\omega)/2\pi, &amp; \omega_0\le\omega\le 3\omega_0\\
0, &amp; |\omega|&gt;3\omega_0
\end{cases} \tag*{（4分）}</span> 系统的频率响应 <span class="tex-math">H(\omega)</span> 为 <span class="tex-math tex-display">H(\omega)=\mathscr{F}\{h(t)\}=\mathscr{F}\{h_0(t-1)\}=H_0(\omega)\mathrm{e}^{-\mathrm{j}\omega} \tag*{（1分）}</span> 故幅频响应 <span class="tex-math">|H(\omega)|=H_0(\omega)</span>，相频响应为 <span class="tex-math">\varphi(\omega)=-\omega</span>，它们的图形如下图所示。（每图 1 分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知<strong>单位阶跃响应</strong>的拉氏变换为 <span class="tex-math">S(s)=\dfrac{2}{(s^2+2s+10)(\mathrm{e}^{4s}-1)}</span>，<span class="tex-math">\mathrm{Re}\{s\}&gt;0</span> 的连续时间 LTI 系统，试求其<strong>单位冲激响应</strong> <span class="tex-math">h(t)</span>。</p>
<p><strong>【解答】</strong> 由于连续时间 LTI 系统的单位冲激响应 <span class="tex-math">h(t)</span> 和其单位阶跃响应的关系为 <span class="tex-math">h(t)=\dfrac{\mathrm{d}}{\mathrm{d}t}s(t)</span>，因此系统函数 <span class="tex-math">H(s)=s\cdot S(s)</span>，即 <span class="tex-math tex-display">H(s)=\frac{2s}{(s^2+2s+10)(\mathrm{e}^{4s}-1)},\quad \mathrm{Re}\{s\}&gt;0. \tag*{（2分）}</span> 并可改写成 <span class="tex-math tex-display">H(s)=\frac{2s\,\mathrm{e}^{-4s}}{[(s+1)^2+9](1-\mathrm{e}^{-4s})}=H_0(s)\frac{1}{1-\mathrm{e}^{-4s}}\cdot\mathrm{e}^{-4s} \tag*{（2分）}</span> 其中 <span class="tex-math tex-display">H_0(s)=\frac{2(s+1)-2}{(s+1)^2+3^2}=\frac{2(s+1)}{(s+1)^2+3^2}-\frac{2}{3}\cdot\frac{3}{(s+1)^2+3^2},\quad \mathrm{Re}\{s\}&gt;-1</span> <span class="tex-math tex-display">\begin{align*}
h_0(t)&amp;=\mathscr{L}^{-1}\{H_0(s)\}=2\mathrm{e}^{-t}\cos 3t\,u(t)-\frac{2}{3}\mathrm{e}^{-t}\sin 3t\,u(t) \qquad\text{（3分）}\\
&amp;\mathscr{L}^{-1}\Big\{\frac{1}{1-\mathrm{e}^{-4s}},\ \mathrm{Re}\{s\}&gt;0\Big\}=\sum_{n=0}^{\infty}\delta(t-4n) \qquad\text{（2分）}\\
&amp;\mathscr{L}^{-1}\{\mathrm{e}^{-4s}\}=\delta(t-4) \qquad\text{（1分）}
\end{align*}</span> 因此，运用拉氏变换的时域卷积性质，可求得 <span class="tex-math tex-display">\begin{align*}
h(t)&amp;=h_0(t)*\Big[\sum_{n=0}^{\infty}\delta(t-4n)\Big]*\delta(t-4)\\
&amp;=\sum_{n=0}^{\infty}h_0\big(t-4(n+1)\big)=\sum_{n=1}^{\infty}h_0(t-4n) \tag*{（3分）}
\end{align*}</span> 其中 <span class="tex-math">h_0(t)=\mathrm{e}^{-t}\Big[2\cos 3t-\dfrac{2}{3}\sin 3t\Big]u(t)</span>。</p>
<p>该系统既因果，又稳定。（2分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>一个长度为 <span class="tex-math">M</span> 点的<strong>数字信号</strong> <span class="tex-math">x[n]</span> <strong>分别通过</strong>两个均为 <span class="tex-math">L</span> 点的 FIR <strong>数字滤波器</strong>（它们的单位冲激响应分别为 <span class="tex-math">h_1[n]</span> 和 <span class="tex-math">h_2[n]</span>）的输出分别是 <span class="tex-math">y_1[n]</span> 和 <span class="tex-math">y_2[n]</span>，现有一个 <span class="tex-math">N</span> 点 FFT 程序（<span class="tex-math">N\ge M+L-1</span>）。试画出<strong>仅用这个 <span class="tex-math">\bm{N}</span> 点 FFT 程序</strong>，高效快速地同时分别计算出 <span class="tex-math">y_1[n]</span> 和 <span class="tex-math">y_2[n]</span> 的<strong>算法框图</strong>，并加以<strong>必要的说明</strong>。（<strong>提示：</strong>数字信号 <span class="tex-math">x[n]</span>，以及 <span class="tex-math">h_1[n]</span> 和 <span class="tex-math">h_2[n]</span> 都属于<strong>实序列</strong>）</p>
<p><strong>【解答】</strong> 仅用 3 次调用的 <span class="tex-math">N</span> 点 FFT 程序，同时分别计算出实序列卷积 <span class="tex-math">y_1[n]=x[n]*h_1[n]</span> 和 <span class="tex-math">y_2[n]=x[n]*h_2[n]</span> 的算法框图如下：（5分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>该算法说明如下：</p>
<p>① 首先用补零的方法把 <span class="tex-math">x[n]</span>、<span class="tex-math">h_1[n]</span> 和 <span class="tex-math">h_2[n]</span> 构造成 3 个 <span class="tex-math">N</span> 点实序列，即 <span class="tex-math tex-display">\begin{align*}
x_0[n]&amp;=\begin{cases}x[n], &amp; n=0,1,\cdots,M-1\\ 0, &amp; n=M,M+1,\cdots,N-1\end{cases} &amp;&amp;\xleftrightarrow{\ N\text{ 点 DFT}\ } X_0(k)\\
\hat h_1[n]&amp;=\begin{cases}h_1[n], &amp; n=0,1,\cdots,L-1\\ 0, &amp; n=L,L+1,\cdots,N-1\end{cases} &amp;&amp;\xleftrightarrow{\ N\text{ 点 DFT}\ } \hat H_1(k)\\
\hat h_2[n]&amp;=\begin{cases}h_2[n], &amp; n=0,1,\cdots,L-1\\ 0, &amp; n=L,L+1,\cdots,N-1\end{cases} &amp;&amp;\xleftrightarrow{\ N\text{ 点 DFT}\ } \hat H_2(k)
\end{align*}</span> 再把两个 <span class="tex-math">N</span> 点实序列 <span class="tex-math">\hat h_1[n]</span> 和 <span class="tex-math">\hat h_2[n]</span> 分别作为实部和虚部，构成一个 <span class="tex-math">N</span> 点复序列 <span class="tex-math">g[n]</span>，即 <span class="tex-math tex-display">g[n]=\hat h_1[n]+\mathrm{j}\,\hat h_2[n]\ \xleftrightarrow{\ N\text{ 点 DFT}\ }\ G(k)=\hat H_1(k)+\mathrm{j}\,\hat H_2(k) \tag*{（2分）}</span> ② 然后，分别用 <span class="tex-math">N</span> 点 FFT 程序计算 <span class="tex-math">x_0[n]</span> 和 <span class="tex-math">g[n]</span> 的 <span class="tex-math">N</span> 点 DFT <span class="tex-math">X_0(k)</span> 和 <span class="tex-math">G(k)</span>，这两个 <span class="tex-math">N</span> 点 DFT 相乘得到 <span class="tex-math">Y_0(k)</span>，即 <span class="tex-math tex-display">Y_0(k)=X_0(k)G(k)=X_0(k)\hat H_1(k)+\mathrm{j}\,X_0(k)\hat H_2(k)</span> 再根据 DFT 的正反变换公式，则有 <span class="tex-math tex-display">y_0[n]=\mathrm{IDFT}\{Y_0(k)\}=\mathrm{DFT}\Big\{\frac{1}{N}Y_0^{*}(k)\Big\}</span> 可以用 <span class="tex-math">N</span> 点 DFT 程序计算 <span class="tex-math">Y_0(k)</span> 的 <span class="tex-math">N</span> 点 IDFT <span class="tex-math">y_0[n]</span>。（4分）</p>
<p>③ <span class="tex-math tex-display">\begin{align*}
y_0[n]&amp;=\mathrm{IDFT}\{Y_0(k)\}=\mathrm{IDFT}\big\{X_0(k)\hat H_1(k)+\mathrm{j}\,X_0(k)\hat H_2(k)\big\}\\
&amp;=x_0[n]*\hat h_1[n]+\mathrm{j}\,x_0[n]*\hat h_2[n]\\
&amp;=y_1[n]+\mathrm{j}\,y_2[n].
\end{align*}</span> 由于 <span class="tex-math">x_0[n]</span>，<span class="tex-math">\hat h_1[n]</span> 和 <span class="tex-math">\hat h_2[n]</span> 分别是 <span class="tex-math">M</span> 点序列 <span class="tex-math">x[n]</span> 和 <span class="tex-math">L</span> 点序列 <span class="tex-math">h_1[n]</span> 与 <span class="tex-math">h_2[n]</span> 补零加长的序列，且 <span class="tex-math">N\ge M+L-1</span>，因此，上述计算出的 <span class="tex-math">y_0[n]</span> 的实部 <span class="tex-math">y_1[n]</span> 和虚部 <span class="tex-math">y_2[n]</span> 正是 <span class="tex-math">x[n]*h_1[n]</span> 和 <span class="tex-math">x[n]*h_2[n]</span>。因此只要对 <span class="tex-math">y_0[n]</span> 取实部和虚部，分别可得到 <span class="tex-math">x[n]*h_1[n]</span> 和 <span class="tex-math">x[n]*h_2[n]</span>，即 <span class="tex-math tex-display">y_1[n]=\mathrm{Re}\{y_0[n]\},\qquad y_2[n]=\mathrm{Im}\{y_0[n]\} \tag*{（4分）}</span></p>
</dd>
</dl>
</div>

## 三、（共 25 分）

<div class="exam-body" v-pre>
<p>已知单位冲激响应为 <span class="tex-math">h(t)=\dfrac{1}{2T}\Big\{\mathrm{Sa}\Big(\dfrac{\pi t}{T}\Big)+2\,\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\dfrac{\pi}{2}\Big)+\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\pi\Big)\Big\}</span> 的连续时间 LTI 系统，其中的函数 <span class="tex-math">\mathrm{Sa}(x)=\dfrac{\sin x}{x}</span>，试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的频率响应 <span class="tex-math">H(\omega)</span>，<strong>并概画出它的幅频响应 <span class="tex-math">\bm{|H(\omega)|}</span> 和相频响应</strong> <span class="tex-math">\varphi(\omega)</span>，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（15 分）</p>
<p><strong>【解答】</strong> <span class="tex-math">h(t)</span> 可以写成 <span class="tex-math tex-display">h(t)=\frac{1}{2T}\mathrm{Sa}\Big(\frac{\pi}{T}t\Big)*\Big[\delta(t)+2\delta\Big(t-\frac{T}{2}\Big)+\delta(t-T)\Big] \tag*{（3分）}</span> 由于 <span class="tex-math tex-display">\frac{1}{T}\mathrm{Sa}\Big(\frac{\pi}{T}t\Big)\ \xleftrightarrow{\ \mathscr{F}\ }\ H_{\mathrm{LP}}(\omega)=\begin{cases}1, &amp; |\omega|&lt;\pi/T\\ 0, &amp; |\omega|&gt;\pi/T\end{cases} \tag*{（2分）}</span> 利用傅里叶变换的时域卷积性质，可以得到该连续时间 LTI 系统的频率响应 <span class="tex-math">H(\omega)</span> <span class="tex-math tex-display">\begin{align*}
H(\omega)&amp;=\frac{1}{2}H_{\mathrm{LP}}(\omega)\Big[1+2\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2}}+\mathrm{e}^{-\mathrm{j}\omega T}\Big]\\
&amp;=\frac{1}{2}H_{\mathrm{LP}}(\omega)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2}}\Big[\mathrm{e}^{\mathrm{j}\frac{\omega T}{2}}+\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2}}\Big]^2\\
&amp;=\frac{1}{2}(1+\cos\omega T)H_{\mathrm{LP}}(\omega)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2}} \tag*{（5分）}
\end{align*}</span> <span class="exam-errata">（勘误：第二行括号内指数原文作 <span class="tex-math">\pm\mathrm{j}\frac{\omega T}{2}</span>，应为 <span class="tex-math">\pm\mathrm{j}\frac{\omega T}{4}</span>）</span> 因此，有 <span class="tex-math tex-display">\left.\begin{aligned}
&amp;|H(\omega)|=\begin{cases}\dfrac{1+\cos\omega T}{2}, &amp; |\omega|&lt;\pi/T\\[1ex] 0, &amp; |\omega|&gt;\pi/T\end{cases}\\
&amp;\varphi(\omega)=-\frac{\omega T}{2}
\end{aligned}\right\}\text{（1分）}</span> 幅频响应 <span class="tex-math">|H(\omega)|</span> 和相频响应 <span class="tex-math">\varphi(\omega)</span> 的图形如下图所示（每图 1 分），它是一个具有线性相位的升余弦低通滤波器。（2分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当系统的输入为 <span class="tex-math">x(t)=\dfrac{\sin(\pi t/2T)}{\pi t}\sin\Big(\dfrac{2\pi t}{T}\Big)+\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\Big(\frac{\pi}{2T}t+\frac{\pi}{4}\Big)\Big]</span> 时，试求系统的输出 <span class="tex-math">y(t)</span>。（10 分）</p>
<p><strong>【解答】</strong> 输入 <span class="tex-math">x(t)</span> 可以看成有两部分之和，即 <span class="tex-math">x(t)=x_1(t)+x_2(t)</span>。（1分）</p>
<p>其中 <span class="tex-math">x_1(t)=x_0(t)\sin\Big(\dfrac{2\pi}{T}t\Big)</span>。由于 <span class="tex-math tex-display">x_0(t)=\frac{\sin\big(\frac{\pi}{2T}t\big)}{\pi t}\ \xleftrightarrow{\ \mathscr{F}\ }\ X_0(\omega)=\begin{cases}1, &amp; |\omega|&lt;\pi/2T\\ 0, &amp; |\omega|&gt;\pi/2T\end{cases}</span> 故 <span class="tex-math">x_1(t)</span> 是带限于 <span class="tex-math">(\pi/2T)</span> 的矩形频谱信号 <span class="tex-math">x_0(t)</span> 的正弦调制信号，正弦载波频率为 <span class="tex-math">\dfrac{2\pi}{T}</span>，它的频谱为： <span class="tex-math tex-display">X_1(\omega)=\mathscr{F}\{x_1(t)\}=\frac{\mathrm{j}}{2}\Big[X_0\Big(\omega+\frac{2\pi}{T}\Big)-X_0\Big(\omega-\frac{2\pi}{T}\Big)\Big].</span> 由此 <span class="tex-math">x_1(t)</span> 通过滤波器的输出频谱 <span class="tex-math">Y_1(\omega)=X_1(\omega)H(\omega)=0</span>。故 <span class="tex-math">x_1(t)</span> 通过滤波器的输出 <span class="tex-math">y_1(t)=0</span>。（4分）</p>
<p><span class="tex-math">x(t)</span> 中的第 2 部分 <span class="tex-math">x_2(t)=\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\frac{\pi}{2T}t+\frac{k\pi}{4}\Big]</span>，这是一个实周期信号的三角级数展开，基波频率 <span class="tex-math">\omega_0=\pi/2T</span>。由于滤波器的频率响应在 <span class="tex-math">k\dfrac{\pi}{2T}</span> 处为： <span class="tex-math tex-display">H\Big(k\frac{\pi}{2T}\Big)=\begin{cases}1, &amp; k=0\\ \frac{1}{2}\mathrm{e}^{-\mathrm{j}\frac{\pi}{4}}, &amp; k=1\\ 0, &amp; k\ge 2\end{cases}</span> 因此只有 <span class="tex-math">x_2(t)</span> 中的直流分量和基波分量可以通过该滤波器，二次及二次以上的谐波均被抑制，故 <span class="tex-math">x_2(t)</span> 通过滤波器的那部分输出为 <span class="tex-math tex-display">y_2(t)=1+\frac{1}{4}\cos\Big[\frac{\pi}{2T}t\Big] \tag*{（4分）}</span> 最后，<span class="tex-math">x(t)</span> 通过系统的输出为 <span class="tex-math tex-display">y(t)=y_1(t)+y_2(t)=1+\frac{1}{4}\cos\Big(\frac{\pi}{2T}t\Big) \tag*{（1分）}</span></p>
</dd>
</dl>
</div>

## 四、（共 35 分）

<div class="exam-body" v-pre>
<p>某数字滤波器在 Z 平面上只有一个 <span class="tex-math">2N</span> 阶极点 <span class="tex-math">z=0</span> 和一个 <span class="tex-math">2N</span> 阶零点 <span class="tex-math">z=-1</span>，并已知该滤波器对常数序列输入具有单位增益。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>数字滤波器的系统函数 <span class="tex-math">H(z)</span>（应确定常数 <span class="tex-math">H_0</span>）及其收敛域；（5 分）</p>
<p><strong>【解答】</strong> 根据数字滤波器的零、极点分布，其系统函数为 <span class="tex-math tex-display">H(z)=H_0(1+z^{-1})^{2N},\quad |z|&gt;0. \tag*{（4分）}</span> 由于滤波器对常数输入的增益为 1，即 <span class="tex-math">H(z)\big|_{z=1}=1</span>，故 <span class="tex-math">H_0=\dfrac{1}{2^{2N}}</span>，因此有 <span class="tex-math tex-display">H(z)=\frac{1}{2^{2N}}(1+z^{-1})^{2N},\quad |z|&gt;0. \tag*{（1分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>数字滤波器的频率响应 <span class="tex-math">\tilde H(\Omega)</span>（或 <span class="tex-math">H(\mathrm{e}^{\mathrm{j}\Omega})</span>），并仍以 <span class="tex-math">N=2</span> 为例，<strong>概画出幅频响应</strong> <span class="tex-math">|\tilde H(\Omega)|</span> 和相频响应 <span class="tex-math">\tilde\varphi(\Omega)</span>，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（7 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\tilde H(\Omega)&amp;=H(z)\big|_{z=\mathrm{e}^{\mathrm{j}\Omega}}=\frac{1}{2^{2N}}(1+\mathrm{e}^{-\mathrm{j}\Omega})^{2N}\\
&amp;=\Big[\cos\frac{\Omega}{2}\Big]^{2N}\mathrm{e}^{-\mathrm{j}N\Omega} \tag*{（3分）}
\end{align*}</span> <span class="tex-math tex-display">\left.\begin{aligned}
&amp;\text{当}\ N=2 \text{ 时，}\ \tilde H(\Omega)=\Big[\cos\frac{\Omega}{2}\Big]^4\mathrm{e}^{-\mathrm{j}2\Omega}\\
&amp;\text{幅频响应 } |\tilde H(\Omega)|=\Big[\cos\frac{\Omega}{2}\Big]^4\\
&amp;\text{相频响应为 } \tilde\varphi(\Omega)=-2\Omega
\end{aligned}\right\}\text{（1分）}</span> 它们的图形如下图所示（每图 1 分）。可见该数字滤波器是线性相位的低通滤波器。（1分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>数字滤波器的单位冲激响应 <span class="tex-math">h[n]</span>，它是 FIR 还是 IIR 滤波器？并以 <span class="tex-math">N=2</span> 为例，概画出 <span class="tex-math">h[n]</span> 的序列图形。（6 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
h[n]&amp;=\mathscr{Z}^{-1}\{H(z)\}=\mathscr{Z}^{-1}\Big\{\frac{(1+z^{-1})^{2N}}{2^{2N}},\ |z|&gt;0\Big\}\\
&amp;=\mathscr{Z}^{-1}\Big\{\sum_{k=0}^{2N}\frac{(2N)!}{k!\,(2N-k)!}z^{-k},\ |z|&gt;0\Big\}\frac{1}{2^{2N}}\\
&amp;=\sum_{k=0}^{2N}\frac{1}{2^{2N}}\frac{(2N)!}{k!\,(2N-k)!}\delta[n-k]. \tag*{（4分）}
\end{align*}</span> 这是一个 <span class="tex-math">(2N+1)</span> 点的二项式系数序列，它是 FIR 数字滤波器。当 <span class="tex-math">N=2</span> 时， <span class="tex-math tex-display">h[n]=\frac{1}{16}\big(\delta[n]+4\delta[n-1]+6\delta[n-2]+4\delta[n-3]+\delta[n-4]\big) \tag*{（1分）}</span> 序列图形如下图所示。（1分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>仍以 <span class="tex-math">N=2</span> 为例，试分别画出基于<strong>系统函数</strong> <span class="tex-math">H(z)</span> 和<strong>单位冲激响应</strong> <span class="tex-math">h[n]</span> 的、该滤波器的<strong>两种</strong>实现结构（或信号流图）；（10 分）</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">N=2</span> 时，基于系统函数的数字滤波器的级联实现结构为（其中 为单位延时单元）（5分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-13.svg" alt="图 13" loading="lazy" /></span></div>
</div>
<p>基于单位冲激响应 <span class="tex-math">h[n]</span> 的 FIR 滤波器直接实现结构为：（5分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-14.svg" alt="图 14" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>为了设计频率响应 <span class="tex-math">\tilde H_1(\Omega)=\tilde H(\Omega-\pi)</span> 的<strong>新的</strong>数字滤波器，它又是什么类型（低通、高通、带通、全通、线性相位、FIR 和 IIR 等）滤波器？并仍以 <span class="tex-math">N=2</span> 为例，画出<strong>新滤波器的两种相应的结构</strong>（或信号流图）。（7 分）</p>
<p><strong>【解答】</strong> 新滤波器 <span class="tex-math tex-display">\tilde H_1(\Omega)=\tilde H(\Omega-\pi)=\frac{1}{2^{2N}}(1-\mathrm{e}^{-\mathrm{j}\Omega})^{2N} \tag*{（1分）}</span> 其系统函数为 <span class="tex-math tex-display">H_1(z)=\frac{1}{2^{2N}}(1-z^{-1})^{2N}. \tag*{（1分）}</span> 单位冲激响应为 <span class="tex-math tex-display">h_1[n]=\sum_{k=0}^{2N}(-1)^k\frac{1}{2^{2N}}\frac{(2N)!}{k!\,(2N-k)!}\delta[n-k]. \tag*{（1分）}</span> 因此，当 <span class="tex-math">N=2</span> 时的两种结构分别为：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-15.svg" alt="图 15" loading="lazy" /></span></div>
</div>
<p>（2分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-16.svg" alt="图 16" loading="lazy" /></span></div>
</div>
<p>（2分）</p>
</dd>
</dl>
</div>

## 五、（本题共 20 分）

<div class="exam-body" v-pre>
<p>长途电信网中由于传输线两端负载不匹配，会产生反射现象，若发射信号为 <span class="tex-math">x_c(t)</span>，经两端多次反射到接收端的信号 <span class="tex-math">y_c(t)</span> 可以表示如下，其中，<span class="tex-math">\alpha</span> 为信号来回反射一次的衰减，<span class="tex-math">T_0</span> 为来回一次的传输延时。 <span class="tex-math tex-display">y_c(t)=\sum_{l=0}^{\infty}\alpha^l x_c(t-lT_0)</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试问从 <span class="tex-math">x_c(t)</span> 到 <span class="tex-math">y_c(t)</span> 的系统是否是的 LTI 系统，并写出它的 <span class="tex-math">h(t)</span>，什么条件下系统稳定？然后，求出它的<strong>逆系统</strong>的单位冲激响应 <span class="tex-math">h_I(t)</span>，此逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 <span class="tex-math">h_I(t)</span> 的方框图。（8 分）</p>
<p><strong>【解答】</strong> 接收端信号 <span class="tex-math">y_c(t)</span> 可写成 <span class="tex-math tex-display">\left.\begin{aligned}
&amp;y_c(t)=x_c(t)*\Big[\sum_{l=0}^{\infty}\alpha^l\delta(t-lT_0)\Big]\\
&amp;\text{故它是一个单位冲激响应 } h(t)=\sum_{l=0}^{\infty}\alpha^l\delta(t-lT_0) \text{ 的因果 LTI 系统，}\\
&amp;\text{系统稳定的条件为 } |\alpha|&lt;1.
\end{aligned}\right\}\text{（3分）}</span> 其系统函数 <span class="tex-math tex-display">H(s)=\mathscr{L}\{h(t)\}=\sum_{l=0}^{\infty}\big(\alpha\mathrm{e}^{-sT_0}\big)^l=\frac{1}{1-\alpha\mathrm{e}^{-sT_0}}</span> <span class="exam-illegible">[原卷字迹不清：此处分值已涂改]</span> 它的逆系统的系统函数为 <span class="tex-math tex-display">H_I(s)=\frac{1}{H(s)}=1-\alpha\mathrm{e}^{-sT_0} \tag*{（2分）}</span> 此逆系统既因果，又稳定。逆系统的单位冲激响应为 <span class="tex-math tex-display">h_I(t)=\delta(t)-\alpha\delta(t-T_0) \tag*{（1分）}</span> 其方框图实现如下图所示。（2分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-17.svg" alt="图 17" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果 <span class="tex-math">x_c(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的<strong>带限信号</strong>，即其频谱 <span class="tex-math">X(\omega)=0</span>，<span class="tex-math">|\omega|&gt;\omega_M</span>，可以用离散时间（数字）信号处理的方法，从 <span class="tex-math">y_c(t)</span> 中恢复出 <span class="tex-math">x_c(t)</span>，处理的方框图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-18.svg" alt="图 18" loading="lazy" /></span></div>
</div>
<p>又已知反射延时 <span class="tex-math">T_0</span> 满足 <span class="tex-math">\pi/\omega_M&lt;T_0&lt;\pi/2\omega_M</span><span class="exam-errata">（勘误：上限原文作 <span class="tex-math">\pi/2\omega_M</span>，据解答应为 <span class="tex-math">2\pi/\omega_M</span>）</span>，若取抽样间隔 <span class="tex-math">T=T_0/2</span>，会产生混叠吗？。并试求在 <span class="tex-math">T=T_0/2</span> 时，上图中数字滤波器的单位冲激响应 <span class="tex-math">h_d[n]</span>，写出其差分方程表示，画出它用三种离散时间基本单元构成的系统方框图（或信号流图）。（12 分）</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">x_c(t)</span> 是带限于 <span class="tex-math">\omega_M</span> 的带限信号，且 <span class="tex-math">\dfrac{\pi}{\omega_M}&lt;T_0&lt;\dfrac{2\pi}{\omega_M}</span>，故题图中的抽样间隔选 <span class="tex-math">T=T_0/2</span> 满足不产生混叠的条件 <span class="tex-math">T\le\dfrac{\pi}{\omega}</span>。（1分）</p>
<p>抽样信号 <span class="tex-math tex-display">\begin{align*}
y_p(t)&amp;=y_c(t)\cdot\sum_{n=-\infty}^{\infty}\delta(t-nT)=\sum_{n=-\infty}^{\infty}y_c(nT)\delta(t-nT)\\
&amp;=\sum_{n=-\infty}^{\infty}\Big\{\sum_{l=0}^{\infty}\alpha^l x_c[(n-2l)T]\Big\}\delta(t-nT)
\end{align*}</span> 转换成的离散时间序列 <span class="tex-math tex-display">y[n]=y_c(nT)=\sum_{l=0}^{\infty}\alpha^l x_c[(n-2l)\,?] \tag*{（3分）}</span> <span class="exam-illegible">[原卷字迹不清：上式 <span class="tex-math">(n-2l)</span> 后字迹不清，据上文应为 <span class="tex-math">T</span>]</span> 为使题图中最后的输出恢复成 <span class="tex-math">x_c(t)</span>，则理想内插滤波器 <span class="tex-math">H_L(\omega)</span> 的输入应为 <span class="tex-math">x_p(t)=\displaystyle\sum_{n=-\infty}^{\infty}x_c(nT)\delta(t-nT)</span>，故序列/冲激串转换器前的离散时间系统的输出应为 <span class="tex-math tex-display">x[n]=x_c(nT) \tag*{（2分）}</span> 因此，离散时间系统的系统函数 <span class="tex-math">H_d(z)</span> 应为 <span class="tex-math tex-display">H_d(z)=\frac{X(z)}{Y(z)}=\frac{X(z)}{\mathscr{Z}\Big\{\sum\limits_{l=0}^{\infty}(\alpha z^{-2})^l\Big\}}=\frac{X(z)}{X(z)\big/(1-\alpha z^{-2})}=1-\alpha z^{-2} \tag*{（2分）}</span> <span class="tex-math tex-display">h_d[n]=\mathscr{Z}^{-1}\{H_d(z)\}=\mathscr{Z}^{-1}\{1-\alpha z^{-2}\}=\delta[n]-\alpha\delta[n-2] \tag*{（1分）}</span> 其差分方程表示为 <span class="tex-math tex-display">x[n]=y[n]-\alpha y[n-2] \tag*{（1分）}</span> 其中 <span class="tex-math">y[n]</span> 是离散时间系统的输入，<span class="tex-math">x[n]</span> 为输出。它的三种基本单元构成的实现结构如下图所示。（2分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-19.svg" alt="图 19" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
