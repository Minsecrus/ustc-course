---
title: "2018 年春季学期信号与系统期中试卷参考解答"
---

# 2018 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2018-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2018-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算以下问题：（每小题 8 分，共 48 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>解：该输入输出关系可以表示为 <span class="tex-math">y(t)=x(t)*h(t)</span>，其中 <span class="tex-math">h(t)=e^{-2t}u(t)</span>，据此可以判断系统是有记忆的、线性的，时不变的，因果的、稳定的、可逆的。（各 1 分，共 6 分）</p>
<p>其逆系统单位冲激响应 <span class="tex-math">h_I(t)</span> 满足关系：<span class="tex-math">h_I(t)*h(t)=\delta(t)</span>。对 <span class="tex-math">h(t)</span> 做微分运算： <span class="tex-math tex-display">\frac{d}{dt}h(t)=\frac{d}{dt}\bigl(e^{-2t}u(t)\bigr)=\Bigl(\frac{d}{dt}e^{-2t}\Bigr)u(t)+e^{-2t}\frac{d}{dt}u(t)=-2e^{-2t}u(t)+\delta(t)</span> <span class="tex-math">h'(t)+2h(t)=\delta(t)</span>，那么 <span class="tex-math">h_I(t)=\delta'(t)+2\delta(t)</span>。 （2 分）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>解：该输入输出关系可以表示为 <span class="tex-math">y[n]=x[n]*h[n]</span>，其中 <span class="tex-math">h[n]=(0.5)^nu[n]</span>，可以判断系统是有记忆的、线性的、时不变的、因果的、稳定的、可逆的。（各 1 分，共 6 分）</p>
<p>其逆系统单位冲激响应 <span class="tex-math">h_I[n]</span> 满足关系：<span class="tex-math">h_I[n]*h[n]=\delta[n]</span>。</p>
<p>该系统及其逆系统的系统函数分别为 <span class="tex-math">H(z)</span>、<span class="tex-math">H_I(z)</span>，则有：<span class="tex-math">H(z)\times H_I(z)=1</span>， <span class="tex-math tex-display">H(z)=1/(1-0.5z^{-1}),\ |z|&gt;0.5,\qquad H_I(z)=1-0.5z^{-1},\qquad h_I[n]=\delta[n]-0.5\delta[n-1]</span> （2 分）</p>
<p>补充（时域求逆系统）： <span class="tex-math tex-display">\begin{aligned}
&amp;h[n]=\frac{1}{2^n}\cdot u[n]\\
\Rightarrow\ &amp;h[n]-0.5h[n-1]=\frac{\delta[n]}{2^n}=\frac{\delta[n]}{2^0}=\delta[n]\\
\Rightarrow\ &amp;h_I[n]=\delta[n]-0.5\delta[n-1]
\end{aligned}</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>解： <span class="tex-math tex-display">h(t)*\phi_1(t)=\delta(t-T)*\sum_{k=-\infty}^{\infty}\delta(t-kT)=\sum_{k=-\infty}^{\infty}\delta(t-kT)=1\times\phi_1(t)</span> 按照 LTI 系统特征函数特征值的定义，可知 <span class="tex-math">\phi_1(t)=\sum\limits_{k=-\infty}^{\infty}\delta(t-kT)</span> 为该系统的特征函数，相应的特征值为 1； （4 分）</p>
<p>与此类似，考虑 <span class="tex-math">\phi_2(t)=\sum\limits_{k=-\infty}^{\infty}\bigl(\frac{1}{2}\bigr)^k\delta(t-kT)</span> 的情况，即 <span class="tex-math tex-display">\begin{aligned}
h(t)*\phi_2(t)&amp;=\delta(t-T)*\sum_{k=-\infty}^{\infty}\Bigl(\frac{1}{2}\Bigr)^k\delta(t-kT)=\sum_{k=-\infty}^{\infty}\Bigl\{\Bigl(\frac{1}{2}\Bigr)^k\delta(t-kT)\Bigr\}*\delta(t-T)\\
&amp;=\sum_{k=-\infty}^{\infty}\Bigl(\frac{1}{2}\Bigr)^k\delta(t-kT-T)\xlongequal{m=k+1}\sum_{m=-\infty}^{\infty}\Bigl(\frac{1}{2}\Bigr)^{m-1}\delta(t-mT)\\
&amp;=2\sum_{m=-\infty}^{\infty}\Bigl(\frac{1}{2}\Bigr)^m\delta(t-mT)=2\times\phi_2(t)
\end{aligned}</span> 可见 <span class="tex-math">\phi_2(t)=\sum\limits_{k=-\infty}^{\infty}\bigl(\frac{1}{2}\bigr)^k\delta(t-kT)</span> 是相应的特征值为 2 的另外一个特征函数。 （4 分）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>解：<span class="tex-math">x(t)=\sum_{k=0}^{\infty}\sin\pi(t-3k)[u(t-3k)-u(t-3k-2)]</span> （2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>解：<span class="tex-math">g_k</span> 满足的代数方程为： <span class="tex-math tex-display">\Bigl(\sum_{k=0}^{\infty}h_k\delta[n-k]\Bigr)*\Bigl(\sum_{k=0}^{\infty}g_k\delta[n-k]\Bigr)=\delta[n]</span> （8 分）</p>
<p>计算的递推算法： <span class="tex-math tex-display">\begin{cases}
h_0\times g_0=1\\
h_1\times g_0+h_0\times g_1=0\\
h_2\times g_0+h_1\times g_1+h_0\times g_2=0\\
h_3\times g_0+h_2\times g_1+h_1\times g_2+h_0\times g_3=0\\
\cdots
\end{cases}
\Rightarrow
\begin{cases}
g_0=1/h_0\\
g_1=-(h_1\times g_0)/h_0\\
g_2=-(h_2\times g_0+h_1\times g_1)/h_0\\
g_3=-(h_3\times g_0+h_2\times g_1+h_1\times g_2)/h_0\\
\cdots
\end{cases}</span> （手写批注：<span class="tex-math">g_1=-\dfrac{h_1}{h_0^2}</span>；<span class="tex-math">g_2</span> 的化简式<span style="color: red">[原卷字迹不清]</span>。）</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>解： <span class="tex-math tex-display">\begin{aligned}
y[n]-\frac{1}{2}y[n-1]&amp;=\sum_{k=0}^{2}\bigl(x[n-k]-2x[n-k-1]\bigr)=x[n]-2x[n-1]+x[n-1]-2x[n-2]\\
&amp;\quad+x[n-2]-2x[n-3]=x[n]-x[n-1]-x[n-2]-2x[n-3]
\end{aligned}</span> 递推算法公式：<span class="tex-math">y[n]=\dfrac{1}{2}y[n-1]+x[n]-x[n-1]-x[n-2]-2x[n-3]</span></p>
<p>代入零起始条件 <span class="tex-math">y[-1]=0</span>，以及输入 <span class="tex-math">x[n]=u[n]</span>，可得零状态响应： <span class="tex-math tex-display">y_{zs}[n]=\frac{1}{2}y[n-1]+u[n]-u[n-1]-u[n-2]-2u[n-3]</span> 依次代入 <span class="tex-math">n=0,1,2,3</span> 可得： （每个序列值 1 分，共 4 分） <span class="tex-math tex-display">\begin{aligned}
y_{zs}[0]&amp;=\frac{1}{2}y[-1]+u[0]-u[-1]-u[-2]-2u[-3]=\frac{1}{2}\times0+1-0-0-2\times0=1\\
y_{zs}[1]&amp;=\frac{1}{2}y[0]+u[1]-u[0]-u[-1]-2u[-2]=\frac{1}{2}\times1+1-1-0-2\times0=\frac{1}{2}\\
y_{zs}[2]&amp;=\frac{1}{2}y[1]+u[2]-u[1]-u[0]-2u[-1]=\frac{1}{2}\times\frac{1}{2}+1-1-1-2\times0=-\frac{3}{4}\\
y_{zs}[3]&amp;=\frac{1}{2}y[2]+u[3]-u[2]-u[1]-2u[0]=\frac{1}{2}\times\frac{-3}{4}+1-1-1-2\times1=-\frac{27}{8}
\end{aligned}</span> 代入非零起始条件 <span class="tex-math">y[-1]=1</span>，以及零输入 <span class="tex-math">x[n]=0</span>，可得零输入响应：</p>
<p><span class="tex-math">y_{zi}[n]=\dfrac{1}{2}y[n-1]</span>，依次代入 <span class="tex-math">n=0,1,2,3</span> 可得： （每个序列值 1 分，共 4 分） <span class="tex-math tex-display">y_{zi}[0]=\frac{1}{2}y[-1]=\frac{1}{2}\times1=\frac{1}{2},\quad
y_{zi}[1]=\frac{1}{2}y[0]=\frac{1}{2}\times\frac{1}{2}=\frac{1}{4},\quad
y_{zi}[2]=\frac{1}{8},\quad
y_{zi}[3]=\frac{1}{16}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>解：该系统的 <span class="tex-math">h(t)</span> 的波形如图 2.1 所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> 图 2.1
</div>
<p>可以判定该系统是因果的，稳定的。 （4 分）</p>
<p>用时域图解卷积的方法：<span class="tex-math">y(t)=x(t)*h(t)=\displaystyle\int_{-\infty}^{\infty}x(\tau)h(t-\tau)\mathrm{d}\tau</span></p></div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> 图 2.2
</div>
<p>图 2.2 中画出了 <span class="tex-math">x(\tau)</span> 和 <span class="tex-math">h(t-\tau)</span> 的函数图形和卷积示意图。<span class="tex-math">y(t)</span> 就是被积函数 <span class="tex-math">x(\tau)h(t-\tau)</span> 曲线下的面积。根据 <span class="tex-math">h(t-\tau)</span> 与 <span class="tex-math">x(\tau)</span> 图形关系，可以发现：对于任意的 <span class="tex-math">t</span>，上述卷积积分的值均为 2。因此，求得系统在 <span class="tex-math">x(t)</span> 输入时的输出是常数信号，即 <span class="tex-math tex-display">y(t)=2</span> （8 分）</p>
<p>补充（另一种解法）： <span class="tex-math tex-display">\begin{aligned}
&amp;x(t)*h''(t)=0\Rightarrow x(t)*h'(t)\equiv \mathrm{const}\\
&amp;x(t)*h'(t)|_{t=0}=0\Rightarrow x(t)*h'(t)\equiv 0 \Rightarrow x(t)*h(t)\equiv \mathrm{const}\\
&amp;x(t)*h(t)|_{t=0}=2\Rightarrow y(t)\equiv 2
\end{aligned}</span></p></div>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>解：<span class="tex-math">x(t)</span> 和 <span class="tex-math">s(t)</span> 的波形分别如图 3.1 和 3.2 所示。 （4 分）</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">图 3.1</td>
<td style="text-align: center;">图 3.2</td>
<td style="text-align: center;">图 3.3</td>
</tr>
</tbody>
</table>
</div>
<p>系统对 <span class="tex-math">x(t)</span> 的响应为 <span class="tex-math">y(t)=x(t)*h(t)</span>，其中，<span class="tex-math">h(t)=s'(t)</span>，其波形见图 3.3，且可表示为： <span class="tex-math tex-display">h(t)=0.5\pi[u(t)-u(t-2)-u(t-4)+u(t-6)]</span> （2 分） <span class="tex-math tex-display">\begin{aligned}
y(t)=x(t)*h(t)&amp;=[\sin\pi tu(t)-\sin\pi(t-2)u(t-2)]*0.5\pi[u(t)-u(t-2)-u(t-4)+u(t-6)]\\
&amp;=\sin\pi tu(t)*[\delta(t)-\delta(t-2)]*0.5\pi u(t)*[\delta(t)-\delta(t-2)-\delta(t-4)+\delta(t-6)]\\
&amp;=0.5\pi\sin\pi tu(t)*u(t)*[\delta(t)-\delta(t-2)]*[\delta(t)-\delta(t-2)-\delta(t-4)+\delta(t-6)]\\
&amp;=(0.5\pi)\sin\pi tu(t)*u(t)*[\delta(t)-2\delta(t-2)+2\delta(t-6)-\delta(t-8)]
\end{aligned}</span> （6 分）</p>
<p>令：<span class="tex-math">y_1(t)=(0.5\pi)\sin\pi tu(t)*u(t)=(0.5\pi)\Bigl[\displaystyle\int_0^{\infty}\sin\pi\tau\mathrm{d}\tau\Bigr]u(t)=\dfrac{(1-\cos\pi t)}{2}u(t)</span>，则有 <span class="tex-math tex-display">\begin{aligned}
y(t)&amp;=y_1(t)-2y_1(t-2)+2y_1(t-6)-y_1(t-8)\\
&amp;=0.5\bigl\{(1-\cos\pi t)u(t)-2[1-\cos\pi(t-2)]u(t-2)\\
&amp;\qquad+2[1-\cos\pi(t-6)]u(t-6)-[1-\cos\pi(t-8)]u(t-8)\bigr\}
\end{aligned}</span> 上述 <span class="tex-math">y_1(t)</span> 和求得的系统输出 <span class="tex-math">y(t)</span> 的波形分别如图 3.4 和 3.5 所示。 （6 分）</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;">图 3.4</td>
<td style="text-align: center;">图 3.5</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>解：1. 表示该因果系统的方程简化为 <span class="tex-math">\dfrac{d^2y(t)}{dt^2}+3\dfrac{dy(t)}{dt}+2y(t)=x(t)*[\delta'(t)+2\delta(t)]</span>（原文如此）</p>
<p>该系统可以表示为两个因果系统的级联，其中表示系统 1 的方程为： <span class="tex-math tex-display">\frac{d^2y(t)}{dt^2}+3\frac{dy(t)}{dt}+2y(t)=x(t)</span> 系统 2 的单位冲激响应为 <span class="tex-math">h_2(t)=\delta'(t)+\delta(t)</span>。</p>
<p>则整个系统在 <span class="tex-math">x(t)=u(t)</span> 时的零状态响应 <span class="tex-math">y_{zs}(t)=u(t)*h(t)=u(t)*h_1(t)*h_2(t)</span>，其中 <span class="tex-math">h_1(t)</span> 是系统 1 的单位冲激响应： <span class="tex-math tex-display">\frac{d^2h_1(t)}{dt^2}+3\frac{dh_1(t)}{dt}+2h_1(t)=\delta(t)</span> 利用方程两边奇异函数匹配的方法，可以得到 <span class="tex-math">h_1(t)</span> 应满足的非零初始条件的齐次方程： <span class="tex-math tex-display">\begin{cases}
\dfrac{d^2h_1(t)}{dt^2}+3\dfrac{dh_1(t)}{dt}+2h_1(t)=0\\[2mm]
h_1'(0+)=1,\quad h_1(0+)=0
\end{cases}</span> 它相应的特征方程是 <span class="tex-math">\lambda^2+3\lambda+2=0</span>，两个特征根为 <span class="tex-math">\lambda_1=-1,\ \lambda_2=-2</span>，则 <span class="tex-math tex-display">h_1(t)=\begin{cases}A_1e^{-t}+A_2e^{-2t}, &amp; t&gt;0\\ 0, &amp; t&lt;0\end{cases}
\text{，利用上述初始条件可得}
\begin{cases}A_1+A_2=0\\ -A_1-2A_2=1\end{cases}
\text{，由此可得}</span> <span class="tex-math">A_1=1,\ A_2=-1</span>，则 <span class="tex-math">h_1(t)=(e^{-t}-e^{-2t})u(t)</span> <span class="tex-math tex-display">\begin{aligned}
y_{zs}(t)=h_1(t)*h_2(t)*u(t)&amp;=(e^{-t}-e^{-2t})u(t)*\{[\delta'(t)+\delta(t)]*u(t)\}\\
&amp;=(e^{-t}-e^{-2t})u(t)*\{\delta(t)+u(t)\}\\
&amp;=(e^{-t}-e^{-2t})u(t)+(e^{-t}-e^{-2t})u(t)*u(t)\\
&amp;=-0.5e^{-2t}u(t)+0.5u(t)
\end{aligned}</span> （10 分）</p>
<p>再求零输入响应 <span class="tex-math">y_{zi}(t)</span>，代入非零起始条件的齐次方程： <span class="tex-math tex-display">\begin{cases}
\dfrac{d^2y_{zi}(t)}{dt^2}+3\dfrac{dy_{zi}(t)}{dt}+2y_{zi}(t)=0\\[2mm]
y(0_-)=1,\ y'(0_-)=-3
\end{cases}</span> 由相应的特征方程和特征根，可得 <span class="tex-math">y_{zi}(t)=B_1e^{-t}+B_2e^{-2t}</span>，利用上述起始条件可得 <span class="tex-math tex-display">\begin{cases}B_1+B_2=1\\ -B_1-2B_2=-3\end{cases}
\text{，得到 } B_1=-1,\ B_2=2\text{，则 } y_{zi}(t)=-e^{-t}+2e^{-2t}</span> （6 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>2.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
<p>（6 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
