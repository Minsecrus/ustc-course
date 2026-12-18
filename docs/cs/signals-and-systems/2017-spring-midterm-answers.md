---
title: "2017 年春季学期信号与系统期中试卷参考解答"
---

# 2017 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2017-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2017-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-midterm/2017-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-\infty}^{t/2}x(\tau)d\tau</span> 如下图所示：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>（6分）</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p><span class="tex-math">y_1[n]=\displaystyle\sum_{k=-\infty}^{n}x[k]=2[1-(0.5)^{n+1}]u[n]</span> 或者该式分段表达。（2分） <span class="tex-math tex-display">y_2[n]=\Delta x[n]=x[n]-x[n-1]=\begin{cases}0, &amp; n&lt;0\\ 1, &amp; n=0\\ -(0.5)^n, &amp; n&gt;0\end{cases}</span> （2分）</p>
<p>（原答案中间一行印作“<span class="tex-math">n=1</span>”，红笔改为“<span class="tex-math">n=0</span>”。）</p>
<p>它们的波形如下图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>（每个小图各 1 分）</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>（注：原答案所印题干中积分下限为 <span class="tex-math">-\infty</span>，以下印刷解答按此作答；红笔将下限改为 <span class="tex-math">t-2</span>，并补充了相应解答，见后。）</p>
<p>该输入输出关系可以表示为 <span class="tex-math">y(t)=x(t)*h(t)</span>，其中 <span class="tex-math">h(t)=e^{-2t}u(t)</span>，据此可以判断系统是有记忆的、线性的，时不变的，因果的、稳定的、可逆的。（各 1 分；原印“各 0.5 分，共 3 分”，手写将 0.5 改为 1）</p>
<p>其逆系统单位冲激响应 <span class="tex-math">h_I(t)</span> 满足关系：<span class="tex-math">h_I(t)*h(t)=\delta(t)</span>。对 <span class="tex-math">h(t)</span> 做微分运算： <span class="tex-math tex-display">\frac{d}{dt}h(t)=\frac{d}{dt}\left(e^{-2t}u(t)\right)=\left(\frac{d}{dt}e^{-2t}\right)u(t)+e^{-2t}\frac{d}{dt}u(t)=-2e^{-2t}u(t)+\delta(t)</span> <span class="tex-math">h'(t)+2h(t)=\delta(t)</span>，那么 <span class="tex-math">h_I(t)=\delta'(t)+2\delta(t)</span>。（原印“3 分”，已被划去）</p>
<p><strong>手写批注（积分下限为 <span class="tex-math">t-2</span> 时）：</strong><span class="tex-math">h(t)=e^{-2t}[u(t)-u(t-2)]</span>（其右侧另有一段被涂改、超出页边的手写式“<span class="tex-math">-e^{-2(t\,\cdots)}u(t-\cdots)</span>”，<span style="color: red">[原卷字迹不清]</span>）， <span class="tex-math tex-display">\begin{cases}
h_1(t)+e^{-4}h_1(t-2)=\delta'(t)+2\delta(t)\quad\text{（原文如此，按推导应为“$-$”）}\\[2pt]
h_1(t)=\displaystyle\sum_{k=0}^{+\infty}e^{-4k}\big(2\delta(t-2k)+\delta'(t-2k)\big)
\end{cases}</span></p>
<p><strong>补充解答：</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;2h(t)+h'(t)=\delta(t)-e^{-4}\delta(t-2)\\
\Rightarrow\ &amp;\sum_{k=0}^{+\infty}e^{-4k}[2h(t-2k)+h'(t-2k)]=\delta(t)\\
\Rightarrow\ &amp;h_{inv}(t)=\sum_{k=0}^{+\infty}e^{-4k}[2\delta(t-2k)+\delta'(t-2k)]
\end{aligned}</span></p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p><span class="tex-math">y(t)=R_{xf}(t)=\displaystyle\int_{-\infty}^{\infty}x(\tau)f^*(\tau-t)d\tau=x(t)*f^*(-t)</span>，那么图 1.5（原文如此）所示系统是 LTI 系统，它的单位冲激响应 <span class="tex-math">h(t)=f^*(-t)</span>。（2分）</p>
<p>系统具有线性、时不变性。（1分）</p>
<p>系统的有记忆性、因果性、稳定性要根据 <span class="tex-math">h(t)</span> 来判断，即：</p>
<p>如果 <span class="tex-math">h(t)=0,\ t\neq0</span>，那么系统具有无记忆性。（1分）</p>
<p>如果 <span class="tex-math">h(t)=0,\ t&lt;0</span> 或 <span class="tex-math">h(t)</span> 为因果信号，那么系统具有因果性。（1分）</p>
<p>如果 <span class="tex-math">\displaystyle\int_{-\infty}^{\infty}|h(t)|&lt;\infty</span> 或 <span class="tex-math">h(t)</span> 为模可积信号，那么系统具有稳定性。（1分）</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p><span class="tex-math tex-display">h(t)*\phi_1(t)=\delta(t-T)*\sum_{k=-\infty}^{\infty}\delta(t-kT)=\sum_{k=-\infty}^{\infty}\delta(t-kT)=1\times\phi_1(t)</span> 按照 LTI 系统特征函数特征值的定义，可知 <span class="tex-math">\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)</span> 为该系统的特征函数，相应的特征值为 1；（3分）</p>
<p>与此类似，考虑 <span class="tex-math">\phi_2(t)=\displaystyle\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)</span> 的情况，即 <span class="tex-math tex-display">\begin{aligned}
h(t)*\phi_2(t)&amp;=\delta(t-T)*\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)=\sum_{k=-\infty}^{\infty}\left\{\left(\frac{1}{2}\right)^k\delta(t-kT)\right\}*\delta(t-T)\\
&amp;=\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT-T)\xlongequal{m=k+1}\sum_{m=-\infty}^{\infty}\left(\frac{1}{2}\right)^{m-1}\delta(t-mT)\\
&amp;=2\sum_{m=-\infty}^{\infty}\left(\frac{1}{2}\right)^m\delta(t-mT)=2\times\phi_2(t)
\end{aligned}</span> 可见 <span class="tex-math">\phi_2(t)=\displaystyle\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)</span> 是相应的特征值为 2 的另外一个特征函数。（3分）</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p><span class="tex-math">x(t)=\displaystyle\sum_{k=0}^{\infty}\sin\pi(t-3k)[u(t-3k)-u(t-3k-2)]</span> （2分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>将 <span class="tex-math">h[n]</span> 序列图形以及对 <span class="tex-math">h[n]</span> 做一阶差分运算得到的序列 <span class="tex-math">\Delta h[n]</span> 图形表示如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>由图可见： <span class="tex-math tex-display">\begin{aligned}
&amp;\Delta h[n]=\delta[n]+h[n-2]\\
&amp;\Delta h[n]=\{\delta[n]-\delta[n-1]\}*h[n]\\
&amp;h[n-2]=\delta[n-2]*h[n]
\end{aligned}</span> 那么： <span class="tex-math tex-display">\begin{aligned}
&amp;\{\delta[n]-\delta[n-1]\}*h[n]=\delta[n]+\delta[n-2]*h[n]\\
&amp;\{\delta[n]-\delta[n-1]-\delta[n-2]\}*h[n]=\delta[n]
\end{aligned}</span> （第一式原答案印作 <span class="tex-math">\{\delta[n]-\delta[n]\}*h[n]</span>，有红笔更正标记。）</p>
<p>所以该系统是可逆的，其逆系统单位冲激响应为： <span class="tex-math tex-display">h_{inv}[n]=\delta[n]-\delta[n-1]-\delta[n-2]</span> （6分）</p>
<p>（批注：简而言之，<span class="tex-math">h[n]-h[n-1]-h[n-2]=\delta[n]</span>。）</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>根据后推方程 <span class="tex-math">h[n]=-0.5h[n-1]+0.5h[n-2]+\sum_{k=0}^{\infty}\delta[n-k]</span>，可得 <span class="tex-math tex-display">\begin{aligned}
h[0]&amp;=-0.5h[-1]+0.5h[-2]+\textstyle\sum_{k=0}^{\infty}\delta[0-k]=-0.5\times0+0.5\times0+1+0+0+\dots=1\\
h[1]&amp;=-0.5h[0]+0.5h[-1]+\textstyle\sum_{k=0}^{\infty}\delta[1-k]=-0.5\times1+0.5\times0+0+1+0+\dots=0.5\\
h[2]&amp;=-0.5h[1]+0.5h[0]+\textstyle\sum_{k=0}^{\infty}\delta[2-k]=-0.5\times0.5+0.5\times1+0+0+1+\dots=1.25
\end{aligned}</span> 依次可得 <span class="tex-math">h[0]=1,\ h[1]=\dfrac{1}{2},\ h[2]=\dfrac{5}{4},\ h[3]=\dfrac{5}{8},\ h[4]=\dfrac{21}{16},\ h[5]=\dfrac{21}{32}</span> （各 1 分）</p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p><span class="tex-math">R_{xy}(t)=x(t)*y^*(-t)=x(t)*y_0(t)</span>，<span class="tex-math">y_0(t)=y^*(-t)=\cos(\pi t)[u(t+2)-u(t)]</span></p>
<p>利用卷积的性质：<span class="tex-math">x(t)*y_0(t)=\dfrac{dx(t)}{dt}*\displaystyle\int_{-\infty}^{t}y_0(\tau)d\tau</span></p>
<p>其中 <span class="tex-math">\dfrac{dx(t)}{dt}=\delta(t)-\delta(t-2)</span>，<span class="tex-math">\displaystyle\int_{-\infty}^{t}y_0(\tau)d\tau=\frac{1}{\pi}\sin\pi t[u(t+2)-u(t)]</span> <span class="tex-math tex-display">\begin{aligned}
R_{xy}(t)&amp;=(1/\pi)\sin(\pi t)[u(t+2)-u(t)]*[\delta(t)-\delta(t-2)]\\
&amp;=(1/\pi)\{\sin(\pi t)u(t+2)-2\sin(\pi t)u(t)+\sin(\pi t)u(t-2)]\}
\end{aligned}</span> （6分）</p>
<p><strong>补充解答</strong>（暴力计算）： <span class="tex-math tex-display">\begin{aligned}
R_{xy}(t)&amp;=\int_{-\infty}^{+\infty}[u(t+\tau)-u(t+\tau-2)]\cdot\cos(\pi\tau)[u(\tau)-u(\tau-2)]d\tau\\
&amp;=[u(t+2)-u(t)]\int_{-t}^{2-t}\cos(\pi\tau)d\tau+[u(t)-u(t-2)]\int_{0}^{2-t}\cos(\pi\tau)d\tau\\
&amp;=\frac{1}{\pi}\{[u(t+2)-u(t)]\sin(\pi t)+[u(t)-u(t-2)]\sin(2\pi-\pi t)\}\\
&amp;=\frac{1}{\pi}[u(t+2)-2u(t)+u(t-2)]\sin(\pi t)
\end{aligned}</span></p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>该信号是功率信号。（2分）</p>
<p>信号 <span class="tex-math">x(t)</span> 的功率为 <span class="tex-math tex-display">P_x=\frac{1}{T}\int_{-T/2}^{T/2}|x(t)|^2dt=\frac{1}{2}\int_{-1}^{1}|x(t)|^2dt</span> 根据信号 <span class="tex-math">x(t)</span> 的对称特性，<span class="tex-math">P_x=\dfrac{1}{2}\displaystyle\int_{-1}^{1}|x(t)|^2dt=4\times\frac{1}{2}\int_{0}^{0.5}(2t)^2dt=\frac{1}{3}</span> （4分）</p>
</dd>
</dl>
</div>

## 二、（共 10 分）

<div class="exam-body" v-pre>
<p>该系统是非因果的。（1分）</p>
<p>该系统是稳定的。（1分）</p>
<p>输出信号 <span class="tex-math">y(t)=0</span> （8分）</p>
<p><strong>补充解答：</strong> <span class="tex-math tex-display">\begin{aligned}
&amp;x(t)*h''(t)=0\Rightarrow x(t)*h'(t)\equiv \mathrm{const}\\
&amp;x(t)*h'(t)|_{t=0}=0\Rightarrow x(t)*h'(t)\equiv 0 \Rightarrow x(t)*h(t)\equiv \mathrm{const}\\
&amp;x(t)*h(t)|_{t=0}=0\Rightarrow y(t)\equiv 0
\end{aligned}</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>1. <span class="tex-math">x(t)*h(t)=y(t)</span>，利用卷积的微分性质则有 <span class="tex-math">x'(t)*h(t)=y'(t)</span> <span class="tex-math tex-display">x(t)=u(t)-u(t-2),\quad x'(t)=\delta(t)-\delta(t-2)</span> <span class="tex-math tex-display">y(t)=[1-\cos\pi t][u(t)-u(t-2)],\quad y'(t)=\pi\sin\pi t[u(t)-u(t-2)]</span> 由于 <span class="tex-math">\delta(t)=x'(t)+x'(t-2)+x'(t-4)+\cdots=\displaystyle\sum_{l=0}^{\infty}x'(t-2l)</span>，根据线性时不变性质： <span class="tex-math tex-display">h(t)=y'(t)+y'(t-2)+y'(t-4)+\cdots=\sum_{l=0}^{\infty}y'(t-2l)</span> <span class="tex-math tex-display">\begin{aligned}
h(t)&amp;=\pi\sin\pi t[u(t)-u(t-2)]+\pi\sin\pi(t-2)[u(t-2)-u(t-4)]+\cdots\\
&amp;=\pi\sin\pi t\,u(t)
\end{aligned}</span> （6分）</p>
<p><span class="tex-math">h(t)</span> 的波形如图 3.1 所示：（3分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>2. 当输入信号为 <span class="tex-math">x_1(t)=u(t)-u(t-1)</span> 时，可把 <span class="tex-math">x_1(t)</span> 表示为原来 <span class="tex-math">x(t)</span> 的线性组合 <span class="tex-math tex-display">x_1(t)=x(t)-x(t-1)+x(t-2)+\cdots=\sum_{l=0}^{\infty}(-1)^l x(t-l)</span> 根据线性时不变性质： <span class="tex-math tex-display">y_1(t)=y(t)-y(t-1)+y(t-2)+\cdots=\sum_{l=0}^{\infty}(-1)^l y(t-l)=\sum_{l=0}^{\infty}y(t-2l)-\sum_{l=0}^{\infty}y(t-2l-1)</span> <span class="tex-math tex-display">y_1(t)=[1-\cos\pi t]u(t)-[1-\cos\pi(t-1)]u(t-1)</span> （3分）</p>
<p>（手写批注：<span class="tex-math">1-\cos\pi(t-1)=1+\cos\pi t</span>。）</p>
<p><span class="tex-math">y_1(t)</span> 的波形如图 3.2 所示。（3分）</p>
<p><strong>补充解答：</strong></p>
<p>1. <span class="tex-math tex-display">\begin{aligned}
&amp;u(t)=\sum_{k=0}^{+\infty}x(t-2k)\\
\Rightarrow\ &amp;s(t)=\sum_{k=0}^{+\infty}y(t-2k)=u(t)\cdot(1-\cos\pi t)\\
\Rightarrow\ &amp;h(t)=s'(t)=\pi\sin(\pi t)u(t)
\end{aligned}</span></p>
<p>2. <span class="tex-math tex-display">y_1(t)=s(t)-s(t-1)=[u(t)-u(t-1)]-[u(t)+u(t-1)]\cos(\pi t)</span></p>
</div>

## 四、（共 15 分）

<div class="exam-body" v-pre>
<p>1. 表示该因果系统的方程简化为 <span class="tex-math">\dfrac{d^2y(t)}{dt^2}+4\dfrac{dy(t)}{dt}+3y(t)=x(t)*u(t)</span></p>
<p>该系统可以表示为两个因果系统的级联，其中表示系统 1 的方程为： <span class="tex-math tex-display">\frac{d^2y(t)}{dt^2}+4\frac{dy(t)}{dt}+3y(t)=x(t)</span> 系统 2 的单位冲激响应为 <span class="tex-math">h_2(t)=u(t)</span>。</p>
<p>则整个系统在 <span class="tex-math">x(t)=\delta(t)</span> 时的零状态响应 <span class="tex-math">y_{zs}(t)</span> 就是整个系统的在起始静止情况下，作为 LTI 系统的单位冲激响应 <span class="tex-math">h(t)=h_1(t)*h_2(t)</span>，那么先求系统 1 的单位冲激响应 <span class="tex-math">h_1(t)</span>： <span class="tex-math tex-display">\frac{d^2h_1(t)}{dt^2}+4\frac{dh_1(t)}{dt}+3h_1(t)=\delta(t)</span> 利用方程两边奇异函数匹配的方法，可以得到 <span class="tex-math">h_1(t)</span> 应满足的非零初始条件的齐次方程： <span class="tex-math tex-display">\begin{cases}
\dfrac{d^2h_1(t)}{dt^2}+4\dfrac{dh_1(t)}{dt}+3h_1(t)=0\\[8pt]
h_1'(0+)=1,\ h_1(0+)=0
\end{cases}</span> 它相应的特征方程是 <span class="tex-math">\lambda^2+4\lambda+3=0</span>，两个特征根为 <span class="tex-math">\lambda_1=-1</span>，<span class="tex-math">\lambda_2=-3</span>，则 <span class="tex-math tex-display">h_1(t)=\begin{cases}A_1e^{-t}+A_2e^{-3t}, &amp; t&gt;0\\ 0, &amp; t&lt;0\end{cases}</span> 利用上述初始条件可得 <span class="tex-math">\begin{cases}A_1+A_2=0\\ -A_1-3A_2=1\end{cases}</span>，由此可得 <span class="tex-math">A_1=0.5</span>，<span class="tex-math">A_2=-0.5</span>。</p>
<p>则 <span class="tex-math">h_1(t)=(0.5e^{-t}-0.5e^{-3t})u(t)</span> <span class="tex-math tex-display">\begin{aligned}
y_{zs}(t)&amp;=h_1(t)*h_2(t)=(0.5e^{-t}-0.5e^{-3t})u(t)*u(t)\\
&amp;=\frac{1}{2}(1-e^{-t})u(t)-\frac{1}{6}(1-e^{-3t})u(t)\\
&amp;=\left(\frac{1}{6}e^{-3t}-\frac{1}{2}e^{-t}+\frac{1}{3}\right)u(t)
\end{aligned}</span> （5分）</p>
<p>（以上 <span class="tex-math">y_{zs}(t)</span> 的计算结果及以下零输入响应、第 2 问均为原答案上的手写解答。）</p>
<p>再求零输入响应 <span class="tex-math">y_{zi}(t)</span>： <span class="tex-math tex-display">\begin{cases}
y_{zi}''(t)+4y_{zi}'(t)+3y_{zi}(t)=0\\
y_{zi}(0_-)=1,\ y_{zi}'(0_-)=5
\end{cases}</span> <span class="tex-math">y_{zi}(t)=B_1e^{-t}+B_2e^{-3t}</span></p>
<p><span class="tex-math">y_{zi}(0_-)=B_1+B_2=1</span></p>
<p><span class="tex-math">y_{zi}'(0_-)=-B_1-3B_2=5</span></p>
<p><span class="tex-math">B_1=4</span>，<span class="tex-math">B_2=-3</span></p>
<p><span class="tex-math">\therefore\ y_{zi}(t)=4e^{-t}-3e^{-3t}</span> （5分）</p>
<p>2. （原答案手写框图，重绘如下）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</div>
