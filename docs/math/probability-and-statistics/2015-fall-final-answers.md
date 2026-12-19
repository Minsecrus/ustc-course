---
title: "2015 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2015 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2015-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2015-fall-final-with-answers) · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2015-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2015-fall-final/2015-fall-final.tex)

</div>

## 一、单项选择填空题（每题 3 分，共 30 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{5}{\sqrt{73}}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\sqrt{\sum_{i=1}^n (X_i-\overline{X})^2}}{\sqrt{n}\,\overline{X}}</span>（答案不唯一）.</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>1. <span class="tex-math tex-display">\begin{align*}
F_X(x)&amp;=P(Y\le x\,|\,Y\ge 1)P(Y\ge 1)+P(0\le x\,|\,Y&lt;1)P(Y&lt;1)\\
&amp;=\begin{cases}
0, &amp; x&lt;0\\[2pt]
\dfrac{1}{\theta}, &amp; 0\le x\le 1;\\[6pt]
\dfrac{x}{\theta}, &amp; x&gt;1.
\end{cases}
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">\begin{align*}
E[X]&amp;=E[X|Y\ge 1]P(Y\ge 1)+E[X|Y&lt;1]P(Y&lt;1)=E[Y|Y\ge 1]P(Y\ge 1)+E[0|Y&lt;1]P(Y&lt;1)\\
&amp;=\frac{\theta-1}{\theta}\,\frac{1+\theta}{2}=\frac{\theta^2-1}{2\theta}.
\end{align*}</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>1. <span class="tex-math">X_1,\dots,X_{100}</span> i.i.d <span class="tex-math">\sim Exp(6)</span> . <span class="tex-math tex-display">\begin{align*}
P\Bigl(15\le \sum_{i=1}^{100}X_i\le 20\Bigr)&amp;=P\Bigl(\frac{15-50/3}{10/6}\le \frac{\sum_{i=1}^{100}X_i-100/6}{\sqrt{100}*1/6}\le \frac{20-50/3}{10/6}\Bigr)\\
&amp;\approx \Phi(2)-\Phi(-1)=\Phi(2)-1+\Phi(1).
\end{align*}</span></p>
<p>2. <span class="tex-math tex-display">P\Bigl(\sum_{i=1}^{n}X_i\le 16\Bigr)=P\Bigl(\frac{\sum_{i=1}^{n}X_i-n/6}{\sqrt{n}/6}\le \frac{16-n/6}{\sqrt{n}/6}\Bigr)\approx \Phi\Bigl(\frac{96-n}{\sqrt n}\Bigr)=0.95.</span> <span class="tex-math tex-display">\frac{96-n}{\sqrt n}=1.645,\qquad n=81.19.</span> 最多可以组装 81 个。</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>1. <span class="tex-math tex-display">E[X]=a+1,\quad E[Y]=a+2.</span> 所以 <span class="tex-math">a</span> 的矩估计为 <span class="tex-math tex-display">\hat a_1=2\overline{X}-\overline{Y}</span> 其中 <span class="tex-math">\overline{X}=\dfrac1n\sum_{i=1}^n X_i</span>，<span class="tex-math">\overline{Y}=\dfrac1n\sum_{i=1}^m Y_i</span><span class="exam-errata">（勘误：<span class="tex-math">\overline{Y}</span> 的系数应为 <span class="tex-math">\dfrac1m</span>）</span>.（<span class="tex-math">a</span> 的矩估计不唯一，比如另一估计为 <span class="tex-math">\hat a_1=(\overline{X}+\overline{Y}-3)/2</span>）</p>
<p>由于似然函数为 <span class="tex-math tex-display">L=exp\Bigl\{-\sum_{i=1}^n(X_i-a)-\frac12\sum_{i=1}^m(Y_i-a)\Bigr\}1_{\{X_{(1)}&gt;a,\,Y_{(1)}&gt;a\}}.</span> 易见似然函数在 <span class="tex-math">a&lt;\min\{X_{(1)},Y_{(1)}\}</span> 时是关于 <span class="tex-math">a</span> 单调递增的。从而得到 <span class="tex-math">a</span> 的极大似然估计为 <span class="tex-math tex-display">\hat a_2=\min\{X_{(1)},Y_{(1)}\}.</span></p>
<p>2. <span class="tex-math tex-display">E[\hat a_1]=E[\overline{X}-\overline{Y}]=a.</span> <span class="exam-errata">（勘误：上式应为 <span class="tex-math">E[\hat a_1]=E[2\overline{X}-\overline{Y}]=a</span>）</span> 对 <span class="tex-math">x&gt;a</span>， <span class="tex-math tex-display">P(\min\{X_{(1)},Y_{(1)}\}\le x)=1-P(\min\{X_{(1)},Y_{(1)}\}&gt;x)=1-\prod_{i=1}^n e^{-(x-a)}\prod_{i=1}^m e^{-\frac{x-a}{2}}=1-e^{-\frac{(2n+m)(x-a)}{2}}.</span> 则 <span class="tex-math">\min\{X_{(1)},Y_{(1)}\}</span> 的密度函数为 <span class="tex-math tex-display">f(x)=\frac{2n+m}{2}e^{-\frac{(2n+m)(x-a)}{2}}1_{\{x&gt;a\}}.</span> 即 <span class="tex-math">\hat a_2\sim Exp\bigl(a,\frac{2}{2n+m}\bigr)</span>。从而 <span class="tex-math tex-display">E[X]=\int_a^\infty x\frac{2n+m}{2}e^{-\frac{(2n+m)(x-a)}{2}}dx=a+\frac{2}{2n+m}</span> 所以基于最大似然估计 <span class="tex-math">\hat a_2</span> 的修正后的无偏估计为 <span class="tex-math tex-display">\hat a_2^*=\hat a_2-\frac{2}{2n+m}</span> 容易得到 <span class="tex-math tex-display">Var(\hat a_1)=4\frac{n+m}{nm}</span> 以及 <span class="tex-math tex-display">Var(\hat a_2^*)=Var(\hat a_2)=\frac{4}{(2n+m)^2}</span> 因此，显然 <span class="tex-math">\hat a_2^*</span> 更有效。</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>1. 此数据为成对数据，利用一样本 t 检验：<span class="tex-math">Z_i=X_i-Y_i</span>，<span class="tex-math">i=1,\dots,10</span>，iid <span class="tex-math">\sim N(\mu,\sigma^2)</span>. <span class="tex-math tex-display">H_0:\mu=0\longleftrightarrow H_1:\mu\ne 0.</span> <span class="tex-math tex-display">T=\frac{\sqrt{10}\sum_{i=1}^{10}(X_i-Y_i)}{S_{X-Y}}\Big|_{H_0}\sim t_9.</span> <span class="exam-errata">（勘误：分子应为 <span class="tex-math">\sqrt{10}(\overline{X-Y})</span> 或 <span class="tex-math">\frac{1}{\sqrt{10}}\sum_{i=1}^{10}(X_i-Y_i)</span>）</span> 代入样本数据有 <span class="tex-math tex-display">t=-0.6048&gt;-t_9(0.025)=-2.262.</span> 因此，我们不拒绝原假设，即在显著性水平 <span class="tex-math">\alpha=0.05</span> 下，实际与预测的平均收益不存在差异。</p>
<p>2. 实际的每股平均收益-预测的每股平均收益 <span class="tex-math tex-display">\hat\mu=\frac{\sum_{i=1}^{10}(X_i-Y_i)}{10}=-0.103&lt;0</span> ，说明从点估计角度来说，分析家是高估了每股的收益。</p>
<p>3. 两个均值之差的 95% 的置信区间为 <span class="tex-math tex-display">\Bigl[-0.103-\frac{S}{\sqrt n}t_9(0.025),\ -0.103+\frac{S}{\sqrt n}t_9(0.025)\Bigr]=[-0.488,0.282]</span> 此置信区间为检验问题（1）的接受域。包含了 0 点，因此检验问题的结论是接受原假设，即可以认为实际的和预测的每股平均收益没有差异。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>这是齐一性检验，计算 <span class="tex-math tex-display">\begin{align*}
\chi^2={}&amp;\frac{(17-18*47/61)^2}{18*47/61}+\frac{(11-15*47/61)^2}{15*47/61}+\frac{(8-15*47/61)^2}{15*47/61}\\
&amp;+\frac{(11-13*47/61)^2}{13*47/61}+\frac{(1-18*14/61)^2}{18*14/61}+\frac{(4-15*14/61)^2}{15*14/61}+\frac{(7-15*14/61)^2}{15*14/61}\\
&amp;+\frac{(2-13*14/61)^2}{13*14/61}=8.389&gt;7.815=\chi_3(0.05).
\end{align*}</span> 在显著性水平 <span class="tex-math">\alpha=0.05</span> 下，四种棉纱的质量有显著性差异。</p>
</div>
