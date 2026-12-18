---
title: "2015 年秋季学期数学分析 B1 第一次测试试卷参考解答"
---

# 2015 年秋季学期数学分析 B1 第一次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-test1) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2015-fall-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test1-answers.pdf) · [⬇️ 下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-test1/2015-fall-test1.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设所给函数为 <span class="tex-math">g</span>。在 <span class="tex-math">x\ne\pm1</span> 时， <span class="tex-math tex-display">g(x)=\frac{(x+1)^2-(x^2+x+2)}{(x-1)(x+1)^2}=\frac1{(x+1)^2}.</span> 若 <span class="tex-math">0&lt;|x-1|&lt;1/2</span>，则 <span class="tex-math">x+1&gt;3/2</span>、<span class="tex-math">|x+3|&lt;9/2</span>，所以 <span class="tex-math tex-display">\left|g(x)-\frac14\right|
=\frac{|x-1|\,|x+3|}{4(x+1)^2}&lt;\frac12|x-1|.</span> 任给 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\min\{1/2,2\varepsilon\}</span>，则 <span class="tex-math">0&lt;|x-1|&lt;\delta</span> 蕴含 <span class="tex-math">|g(x)-1/4|&lt;\varepsilon</span>。由定义， <span class="tex-math">\boxed{\lim_{x\to1}g(x)=1/4}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有理化后，原数列为 <span class="tex-math">\displaystyle\frac{(-1)^n}{\sqrt{1+(-1)^n/n}+1}</span>。分母趋于 <span class="tex-math">2</span>，所以偶数子列趋于 <span class="tex-math">1/2</span>，奇数子列趋于 <span class="tex-math">-1/2</span>，全数列不收敛。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">a_n=(n!)^k/n^n</span>，<span class="tex-math">k</span> 为固定正整数。相邻项比值为 <span class="tex-math tex-display">\frac{a_{n+1}}{a_n}=(n+1)^{k-1}\left(1+\frac1n\right)^{-n}.</span> 当 <span class="tex-math">k=1</span>，比值趋于 <span class="tex-math">e^{-1}&lt;1</span>，从某项起可由比值小于固定 <span class="tex-math">q&lt;1</span> 推出 <span class="tex-math">a_n\to0</span>。当 <span class="tex-math">k\ge2</span>，比值趋于 <span class="tex-math">+\infty</span>，从某项起大于 <span class="tex-math">2</span>，故 <span class="tex-math">a_n\to+\infty</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\exp\left[\lim_{n\to\infty}n\ln\left(1+2\sin\frac1n\right)\right]\\
&amp;=\exp\left[\lim_{n\to\infty}n\ln\left(1+\frac2n+o\left(\frac1n\right)\right)\right]
=\exp\left[\lim_{n\to\infty}n\left(\frac2n+o\left(\frac1n\right)\right)\right]=e^2.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>原式 <span class="tex-math">\displaystyle=\lim_{x\to1}\frac{(x+3)(x-1)}{2(x-1)(x+5)}=\lim_{x\to1}\frac{x+3}{2(x+5)}=\frac13</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>原式 <span class="tex-math">\displaystyle=\lim_{x\to0}\frac{1-\frac12x^2-1+\frac12(2x)^2}{x^2}=\frac32</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>沿 <span class="tex-math">x=2n\pi+\pi/2</span> 函数值为 <span class="tex-math">x\to+\infty</span>，沿 <span class="tex-math">x=2n\pi+3\pi/2</span> 为 <span class="tex-math">-x\to-\infty</span>，故无上界也无下界，即无界。沿 <span class="tex-math">x=n\pi</span> 的值却恒为 <span class="tex-math">0</span>，所以绝对值不趋于无穷，既不是无穷大量，也不趋于任一符号的无穷。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\varlimsup_{n\to\infty}\frac{n+1}{2n-1}\sin\frac{n\pi}2=\frac12</span>，<span class="tex-math">\displaystyle\varliminf_{n\to\infty}\frac{n+1}{2n-1}\sin\frac{n\pi}2=-\frac12</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>递推保证 <span class="tex-math">a_n&gt;0</span>，且 <span class="tex-math">a_{n+1}^2-a_n^2=2+1/a_n^2\ge2</span>，所以 <span class="tex-math">a_n^2\ge2n-1</span>，从而 <span class="tex-math">1/a_n^2\to0</span>。由 Stolz 定理， <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_n^2}{n}=\lim_{n\to\infty}(a_{n+1}^2-a_n^2)=2.</span> 取正平方根得 <span class="tex-math">\lim a_n/\sqrt n=\sqrt2</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math tex-display">a_{n+1}-a_n=\frac12\left(1-\frac1n\right)(a_n-a_{n-1})&gt;0,</span> <span class="tex-math tex-display">a_{n+1}-a_n&lt;\frac12(a_n-a_{n-1})\le\frac1{2^{n-1}}.</span> 因此 <span class="tex-math">\displaystyle a_n&lt;1+1+\frac12+\frac1{2^2}+\cdots+\frac1{2^{n-1}}&lt;3</span>。单调有界，所以收敛。</p>
</dd>
</dl>
</div>
