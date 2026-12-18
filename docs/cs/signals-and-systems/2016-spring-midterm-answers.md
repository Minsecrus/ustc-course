---
title: "2016 年春季学期信号与系统期中试卷参考解答"
---

# 2016 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2016-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2016-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-spring-midterm/2016-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对以下系统的有记忆性、线性性、时不变性、因果性、稳定性、可逆性进行简要判断（每小题 5 分、共 10 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<table>
<thead>
<tr>
<th style="text-align: center;">记忆</th>
<th style="text-align: center;">线性</th>
<th style="text-align: center;">时不变</th>
<th style="text-align: center;">因果</th>
<th style="text-align: center;">稳定</th>
<th style="text-align: center;">可逆</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
</tr>
</tbody>
</table>
<p>可逆性相关内容：<span class="tex-math">2y[n]-y[n-1]=\frac{1}{2}x[n-2]</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<table>
<thead>
<tr>
<th style="text-align: center;">记忆</th>
<th style="text-align: center;">线性</th>
<th style="text-align: center;">时不变</th>
<th style="text-align: center;">因果</th>
<th style="text-align: center;">稳定</th>
<th style="text-align: center;">可逆</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
<td style="text-align: center;"><span class="tex-math">\checkmark</span></td>
</tr>
</tbody>
</table>
<p>可逆性相关内容：<span class="tex-math">y(t)=e^{-2t}[u(t)-u(t-2)]*x(t+2)</span>，参考 2016–2017 学年期中试卷一、3。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>计算以下问题：（每小题 8 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><span class="tex-math tex-display">y[n]=\frac{1+(-1)^n}{2}(u[n]-u[n-6])</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
R_{xy}(t)&amp;=x(t)*y(-t)\\
&amp;=\{u(t)*[\delta(t)-\delta(t-2)]\}*\{\cos(\pi t)u(t)*[\delta(t+2)-\delta(t)]\}\\
&amp;=\cos(\pi t)u(t)*u(t)*[\delta(t)-\delta(t-2)]*[\delta(t+2)-\delta(t)]\\
&amp;=\frac{\sin(\pi t)}{\pi}[u(t-2)-2u(t)+u(t+2)]
\end{aligned}</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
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
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">-0.25</span></td>
<td style="text-align: center;"><span class="tex-math">0.5</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">y_{zs}[n]</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-1</span></td>
<td style="text-align: center;"><span class="tex-math">-0.75</span></td>
<td style="text-align: center;"><span class="tex-math">0.75</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>功率 <span class="tex-math">=1/3</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>参考 2017–2018 学年期中试卷一、5。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{aligned}
&amp;y(t)=h(t)*u(t)*[\delta(t)-\delta(t-1)]=h(t)*x(t)\\
\Rightarrow\ &amp; x(t)=u(t)-u(t-1)
\end{aligned}</span></p>
<p>2. <span class="tex-math tex-display">\begin{aligned}
&amp;h(t)+h'(t)=\delta(t)\\
\Rightarrow\ &amp; h_{inv}(t)=\delta(t)+\delta'(t)
\end{aligned}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
&amp;x(t)*h''(t)=0\Rightarrow x(t)*h'(t)\equiv \mathrm{const}\\
&amp;x(t)*h'(t)|_{t=0}=0\Rightarrow x(t)*h'(t)\equiv 0 \Rightarrow x(t)*h(t)\equiv \mathrm{const}\\
&amp;x(t)*h(t)|_{t=0}=0.5\Rightarrow y(t)\equiv 0.5
\end{aligned}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{aligned}
s(t)&amp;=\sum_{k=0}^{+\infty}y(t-2k)\\
&amp;=[u(t)-u(t-1)]t+u(t-1)\\
&amp;=tu(t)-(t-1)u(t-1)
\end{aligned}</span></p>
<p>2. <span class="tex-math tex-display">\begin{aligned}
&amp;h(t)=s'(t)=u(t)-u(t-1)\\
&amp;h'(t)=\delta(t)-\delta(t-1)\\
&amp;h'(t)*x_1(t)=\sin(\pi t)[u(t)-u(t-2)]\\
&amp;y_1(t)=\int_{-\infty}^{t}h'(t)*x_1(t)\, dt=\frac{1-\cos(\pi t)}{\pi}[u(t)-u(t-2)]
\end{aligned}</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>1. <span class="tex-math tex-display">\begin{aligned}
&amp;y_{zi}(t)=(t+1)e^{-t}u(t)\\
&amp;\int_{0}^{\infty}x(t-\tau)d\tau=x(t)*u(t)\Rightarrow h_1(t)=u(t)\\
&amp;h_2(t)=te^{-t}u(t)\\
&amp;y_{zs}(t)=h_1(t)*h_2(t)*x(t)=[1-(1+t)e^{-t}]u(t)
\end{aligned}</span></p>
</dd>
</dl>
</div>
