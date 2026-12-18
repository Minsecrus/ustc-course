---
title: "2022 年春季学期信号与系统期中试卷参考解答"
---

# 2022 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2022-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2022-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>(a) <span class="tex-math tex-display">\begin{aligned}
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
<p>图 2.1： <span class="tex-math tex-display">\begin{aligned}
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
<p>（原参考答案仅对图 2.2 所示离散时间系统 <span class="tex-math">y[n]=x[n-1]-x[n]</span> 作出判断。）</p>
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
<p>功率信号，<span class="tex-math">P=0.5</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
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
<p><span class="tex-math tex-display">\begin{aligned}
h'(t)*x(t)&amp;=\pi\cos(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
h(t)*x(t)&amp;=\int_0^t h'(t)*x(t)\,dt\\
&amp;=2\sin(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
&amp;=2\sin(\pi t/2)[u(t)-2u(t-2)+u(t-4)]
\end{aligned}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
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
<p><span class="tex-math tex-display">\left\{\begin{array}{c}
y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\sum_{k=1}^{\infty}x[n-k]\\
y[n-1]-1.5y[n-2]+0.5y[n-3]=x[n-1]+\sum_{k=1}^{\infty}x[n-1-k]
\end{array}\right.</span> 两式相减得 <span class="tex-math tex-display">y[n]-2.5y[n-1]+2y[n-2]-0.5y[n-3]=x[n]</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>零输入： <span class="tex-math tex-display">y_{zi}=(3t+1)e^{-t}u(t)</span> 零状态：</p>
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
</dd>
</dl>
</dd>
</dl>
</div>
