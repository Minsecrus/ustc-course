---
title: "2010 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2010 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2010-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2010-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2010-fall-final-answers.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2010-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2010-fall-final/2010-fall-final.tex)

</div>

## 一、填空判断选择题（每题 3 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">5/12</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">N(0,\sigma^2/n)</span>，<span class="tex-math">\chi^2_n</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">2\lambda\mathrm{e}^{-2\lambda z}I(z&gt;0)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">3/\sqrt{21}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">P(A),P(B)</span> 至少一个为 <span class="tex-math">0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>无偏性，相合性，均方误差准则，渐近正态性</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>B</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>(1) <span class="tex-math">\dfrac{0.98\times1\%}{0.98\times1\%+0.02\times99\%}=\dfrac{49}{148}=0.3311</span></p>
<p>(2) <span class="tex-math">\dfrac{0.98^2\times1\%}{0.98^2\times1\%+0.02^2\times99\%}=0.9604</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>(1) 由对称性，<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 有相同的边际密度，<span class="tex-math">f(x)=\begin{cases}x+1, &amp; -1\leq x&lt;0,\\ 1-x, &amp; 0\leq x\leq1.\end{cases}</span></p>
<p>(2) 显然 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 不独立，不相关。</p>
<p>(3) 易得 <span class="tex-math">f(y|x)=\dfrac{1}{2(1-x)}I(x-1\leq Y\leq1-x)</span>，其中 <span class="tex-math">0&lt;x&lt;1</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>(1) <span class="tex-math">\hat p=\dfrac{n_1+n_2}{3n}</span>；<span class="tex-math">\tilde p=\dfrac{3-\bar X}{4}</span>，其中 <span class="tex-math">\bar X=\dfrac{n_1+2*n_2+3*n_3}{n}</span>；</p>
<p>(2) 由于 <span class="tex-math">En_1=np</span>，<span class="tex-math">En_2=2np</span>，<span class="tex-math">En_3=n(1-3p)</span>，故知 <span class="tex-math">\hat p</span> 和 <span class="tex-math">\tilde p</span> 均为无偏估计，容易得到 <span class="tex-math">var(\hat p)=\dfrac{p(1-3p)}{3n}</span>，而 <span class="tex-math">var(\tilde p)=\dfrac{3p-8p^2}{8n}</span>，于是由 <span class="tex-math">var(\hat p)&lt;var(\tilde p)</span> 知似然估计 <span class="tex-math">\hat p</span> 更有效。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>此为成对检验问题。记 <span class="tex-math">X</span> 表示参加前后的体重差，由题设知 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>。从而从保护消费者角度来看，考虑假设 <span class="tex-math">H_0:\mu\leq5\leftrightarrow H_1:\mu&gt;5</span>，易知此假设的水平 <span class="tex-math">\alpha</span> 检验法则为 <span class="tex-math tex-display">\text{当 } \sqrt n\,\frac{\bar X-5}{S}&gt;t_\alpha(n-1) \text{ 时拒绝原假设，否则不足以拒绝原假设}</span></p>
<p>(1) 当 <span class="tex-math">\alpha=0.05</span> 时，计算得 <span class="tex-math">\bar X=3.758</span>，<span class="tex-math">S=1.184575</span>，<span class="tex-math">n=10</span>，故 <span class="tex-math">\sqrt n\,\frac{\bar X-5}{S}=-3.315577&lt;t_{0.05}(9)=1.833</span>，从而在 <span class="tex-math">0.05</span> 水平下不足以拒绝原假设，即该减肥机构的宣传不足以可信。</p>
<p>(2) 其 <span class="tex-math">95\%</span> 置信区间为 <span class="tex-math">\left[\bar X-\frac{S}{\sqrt n}t_{0.025}(9),\ \bar X+\frac{S}{\sqrt n}t_{0.025}(9)\right]</span>，带入数据得到 <span class="tex-math">[2.91,4.61]</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>(1) 原假设可以表述为“<span class="tex-math">H_0</span>：选民政治倾向与性别无关”。</p>
<p>(2) 在显著性水平 <span class="tex-math">0.05</span> 下，对假设 <span class="tex-math">H_0</span>，根据拟合优度检验方法知 <span class="tex-math tex-display">\begin{align*}
\chi^2 ={}&amp; (279-444*577/980)^2/(444*577/980)+(73-120*577/980)^2/(120*577/980)\\
&amp;+(225-577*416/980)^2/(577*416/980)+(165-403*444/980)^2/(403*444/980)\\
&amp;+(47-120*403/980)^2/(120*403/980)+(191-403*416/980)^2/(403*416/980)\\
={}&amp;7.009544
\end{align*}</span> 自由度为 <span class="tex-math">2</span>，从而有 <span class="tex-math">\chi^2=7.009544&gt;5.99</span>，因而拒绝原假设，即拒绝“选民的政治倾向与性别无关”这一假设。</p>
</dd>
</dl>
</div>
