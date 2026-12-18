---
title: "2022 年春季学期信号与系统期中试卷及参考解答"
---

# 2022 年春季学期信号与系统期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2022-spring-midterm) / [答案](/cs/signals-and-systems/2022-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对下列连续或离散时间 LTI 系统的 <span class="tex-math">h(t)</span> 或 <span class="tex-math">h[n]</span> 和 <span class="tex-math">x(t)</span> 或 <span class="tex-math">x[n]</span>，分别试求：<strong>（共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p><span class="tex-math">h(t)=[\sin\pi t]u(t-1)</span>，<span class="tex-math">x(t)=u(t)-u(t-2)</span></p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p><span class="tex-math">h[n]=\delta[n]+a^nu[n-1]</span>，<span class="tex-math">x[n]=u[n+2]-u[n-3]</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>概画出 <span class="tex-math">h(t)</span> 或 <span class="tex-math">h[n]</span> 和 <span class="tex-math">x(t)</span> 或 <span class="tex-math">x[n]</span> 的波形或序列图形；（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该连续或离散时间系统的输出 <span class="tex-math">y(t)</span> 或 <span class="tex-math">y[n]</span>，并概画出它们的波形或序列图形；（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>写出该连续或离散时间 LTI 系统的单位阶跃响应 <span class="tex-math">s(t)</span> 或 <span class="tex-math">s[n]</span>。（4 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) <span class="tex-math tex-display">\begin{aligned}
y(t)&amp;=h(t)*x(t)\\
&amp;=-\sin(\pi t)u(t)*\delta(t-1)*u(t)*[\delta(t)-\delta(t-2)]\\
&amp;=-\frac{1+\cos(\pi t)}{\pi}[u(t-1)-u(t-3)]\\
s(t)&amp;=h(t)*u(t)\\
&amp;=-\sin(\pi t)u(t)*\delta(t-1)*u(t)\\
&amp;=-\frac{1+\cos(\pi t)}{\pi}u(t-1)
\end{aligned}</span></p>
<p>(b) <span class="tex-math">h[n]</span> 的序列图形要按照 <span class="tex-math">a</span> 的大小分类讨论，<span class="tex-math">y[n]</span> 和 <span class="tex-math">s[n]</span> 也要按 <span class="tex-math">a=1</span> 和 <span class="tex-math">a\neq 1</span> 分类讨论。这里只讨论 <span class="tex-math">a\neq 1</span> 的情况。 <span class="tex-math tex-display">\begin{aligned}
h[n]&amp;=a^nu[n]\\
y[n]&amp;=h[n]*x[n]\\
&amp;=a^nu[n]*u[n]*(\delta[n+2]-\delta[n-3])\\
&amp;=\frac{1-a^{n+1}}{1-a}u[n]*(\delta[n+2]-\delta[n-3])\\
&amp;=\frac{1-a^{n+3}}{1-a}u[n+2]-\frac{1-a^{n-2}}{1-a}u[n-3]\\
s[n]&amp;=h[n]*u[n]=\frac{1-a^{n+1}}{1-a}u[n]
\end{aligned}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>对下列连续或离散时间系统，写出关系并判断性质。<strong>（共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由图 2.1 和图 2.2 所示的连续和离散时间系统，试写出它们的输入输出信号变换关系（8 分）</p>
<p>（右图离散时间系统中基本单元分别为以 2 为单位的抽取及内插零）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 2.1</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2.2</p>
</div>
</div>
<p><strong>【解答】</strong> 图 2.1： <span class="tex-math tex-display">\begin{aligned}
z(t)&amp;=x(t)*e^{-2t}u(t)\\
R_{xz}(t)&amp;=x(t)*z^*(-t)\\
&amp;=x(t)*x^*(-t)*e^{2t}u(-t)
\end{aligned}</span> 不要太纠结这道题（）</p>
<p>图 2.2：</p>
<p>抽取–内插零–单位延时：先取偶数序号的信号，再延时；</p>
<p>单位延时–抽取–内插零：先延时，再取延时后的偶数序号的信号，也就是延时前奇数序号的信号。</p>
<p>以上两个相加，整体效果就是原始信号被单位延时，即 <span class="tex-math">x[n-1]</span>。 <span class="tex-math tex-display">y[n]=x[n-1]-x[n]=-\Delta x[n]</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 1. 小题的基础上判断系统的四个性质，即<strong>a)线性，b)时不变性，c)因果性，d)稳定性 e)记忆性 f)可逆性</strong>。不要求严格证明，但需说明作出判断的主要理由。<strong>（12 分）</strong></p>
<p><strong>【解答】</strong> （原参考答案仅对图 2.2 所示离散时间系统 <span class="tex-math">y[n]=x[n-1]-x[n]</span> 作出判断。）</p>
<p>线性：<span class="tex-math">\checkmark</span></p>
<p>时不变：<span class="tex-math">\checkmark</span></p>
<p>因果：<span class="tex-math">\checkmark</span>输出只与 <span class="tex-math">n</span> 和 <span class="tex-math">n</span> 之前的输入有关</p>
<p>稳定性：<span class="tex-math">\checkmark</span></p>
<p>记忆性：<span class="tex-math">\checkmark</span>输出与 <span class="tex-math">x[n-1]</span> 有关</p>
<p>可逆性：<span class="tex-math">\times</span>输入任意常信号，输出均为 0</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>试求下列小题： <strong>（每小题 10 分，共 20 分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知周期信号 <span class="tex-math">\tilde{x}(t)</span> 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 3.1</p>
</div>
<p><strong>【解答】</strong> 功率信号，<span class="tex-math">P=0.5</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于下图所示的连续时间信号 <span class="tex-math">x_1(t)</span> 和 <span class="tex-math">x_2(t)</span>，试求它们的互相关函数 <span class="tex-math">R_{x_1x_2}(t)</span>，并概画出其波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
R_{x_1x_2}&amp;=x_1(t)*x_2^*(-t)\\
&amp;=x_1(t)*x_2(t)\\
&amp;=j\{x_1(t)*[-\delta(t+4)+\delta(t-4)]\}\\
&amp;=j\{-(t+9)u(t+9)+2(t+8)u(t+8)-(t+7)u(t+7)\\
&amp;\qquad+(t-7)u(t-7)-2(t-8)u(t-8)+(t-9)u(t-9)\}
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某连续时间 LTI 系统单位冲激响应 <span class="tex-math">h(t)</span> 和输入 <span class="tex-math">x(t)</span> 如下图所示，<span class="tex-math">x(t)</span> 中的每一段曲线均为<strong>半个周期的余弦曲线，且</strong> <span class="tex-math">x(t)=0;\ t&lt;0</span>。试求其输出 <span class="tex-math">y(t)</span>，并概画出它的波形。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
h'(t)*x(t)&amp;=\pi\cos(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
h(t)*x(t)&amp;=\int_0^t h'(t)*x(t)\,dt\\
&amp;=2\sin(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
&amp;=2\sin(\pi t/2)[u(t)-2u(t-2)+u(t-4)]
\end{aligned}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>由如下方程和非零起始条件表征的离散时间<strong>因果</strong>系统：<strong>（15 分）</strong> <span class="tex-math tex-display">\begin{cases}
y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\displaystyle\sum_{k=1}^{\infty}x[n-k]\\[2ex]
y[-1]=3,\quad y[-2]=1
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试用差分方程的<strong>递推算法</strong>，计算该系统在输入 <span class="tex-math">x[n]=\delta[n]</span> 时的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>，至少分别计算出前 4 个序列值。（10 分）</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">y_{zi}[n]</span></td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">4.5</td>
<td style="text-align: center;">4.75</td>
<td style="text-align: center;">4.875</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">y_{zs}[n]</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2.5</td>
<td style="text-align: center;">4.25</td>
<td style="text-align: center;">6.125</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于用同样方程表示的离散时间<strong>因果 LTI 系统</strong>，试用<strong>最少数目的</strong>三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。（5 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\left\{\begin{array}{c}
y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\sum_{k=1}^{\infty}x[n-k]\\
y[n-1]-1.5y[n-2]+0.5y[n-3]=x[n-1]+\sum_{k=1}^{\infty}x[n-1-k]
\end{array}\right.</span> 两式相减得 <span class="tex-math tex-display">y[n]-2.5y[n-1]+2y[n-2]-0.5y[n-3]=x[n]</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>由如下微分方程和起始条件表征的连续时间因果系统，试分别求：<strong>（15 分）</strong> <span class="tex-math tex-display">y''(t)+2y'(t)+y(t)=x'(t)\ ;\qquad y(0_-)=1\ ,\quad y'(0_-)=2</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">x(t)=\mathrm{e}^{-3t}u(t)</span> 时的系统输出 <span class="tex-math">y(t)</span>，<span class="tex-math">t\geq 0</span>。并指出其零输入响应和零状态响应。（10 分）</p>
<p><strong>【解答】</strong> 零输入： <span class="tex-math tex-display">y_{zi}=(3t+1)e^{-t}u(t)</span> 零状态：</p>
<p>级联法 <span class="tex-math tex-display">\begin{aligned}
h_1(t)&amp;=\delta'(t)\\
h_2(t)&amp;=te^{-t}u(t)\\
h(t)&amp;=h_1(t)*h_2(t)=(1-t)e^{-t}u(t)\\
y_{zs}(t)&amp;=h(t)*x(t)=\left(\frac{3}{4}e^{-t}-\frac{3}{4}e^{-3t}-\frac{1}{2}te^{-t}\right)u(t)
\end{aligned}</span> 函数项匹配法 <span class="tex-math tex-display">\begin{aligned}
\text{设 }h(t)&amp;=(Ate^{-t}+Be^{-t})u(t)\\
\Rightarrow h'(t)&amp;=(Ae^{-t}-Ate^{-t}-Be^{-t})u(t)+B\delta(t)\\
h''(t)&amp;=(-2Ae^{-t}+Ate^{-t}+Be^{-t})u(t)+(A-B)\delta(t)+B\delta'(t)
\end{aligned}</span> 对比系数解得 <span class="tex-math">A=-1</span>，<span class="tex-math">B=1</span>，结果与级联法一致。</p>
<p>总响应： <span class="tex-math tex-display">y(t)=y_{zi}(t)+y_{zs}(t)=\left(\frac{7}{4}e^{-t}-\frac{3}{4}e^{-3t}+\frac{5}{2}te^{-t}\right)u(t)</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>对于用同样方程表示的连续时间<strong>因果 LTI 系统</strong>，试用<strong>最少数目的</strong>三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
