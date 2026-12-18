---
title: "2013 年秋季学期数学分析 B1 第一次测试试卷及参考解答"
---

# 2013 年秋季学期数学分析 B1 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test1) / [答案](/math/mathematical-analysis-b1/2013-fall-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test1-with-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test1/2013-fall-test1.tex) · [🗂️ 原合集（第 5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）用数列极限的定义证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac n{2n+(-1)^n\sqrt2}=\frac12</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N=\left[\dfrac{\sqrt2}{2\varepsilon}\right]+1</span>，<span class="tex-math">\forall n&gt;N</span>，有 <span class="tex-math tex-display">\left|\frac n{2n+(-1)^n\sqrt2}-\frac12\right|=\left|\frac{(-1)^n\sqrt2}{2(2n+(-1)^n\sqrt2)}\right|\le\frac{\sqrt2}{2n}&lt;\varepsilon.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（18 分，每小题 9 分）判别下面两个极限是否收敛：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}(-1)^{[x]}\frac x{x+1}</span>；</p>
<p><strong>【解答】</strong> 不收敛。记 <span class="tex-math">f(x)=(-1)^{[x]}\dfrac x{x+1}</span>，取 <span class="tex-math">a_n=2n-1</span>，<span class="tex-math">b_n=2n</span>。有 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=\lim_{n\to\infty}b_n=+\infty</span>，但 <span class="tex-math tex-display">\lim_{n\to\infty}f(a_n)=-1,\qquad\lim_{n\to\infty}f(b_n)=1.</span> 所以不收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{(-1)^{k-1}\ln k}{k^3}</span>。</p>
<p><strong>【解答】</strong> 收敛。记 <span class="tex-math">u_k=\dfrac{\ln k}{k^3}</span>，则 <span class="tex-math">u_{k+1}&lt;u_k</span>（<span class="tex-math">k\ge2</span>），且 <span class="tex-math">u_k\to0</span>。由交错级数审敛法（Leibniz 判别法）知收敛。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（32 分，每小题 8 分）求下列极限：（其中 <span class="tex-math">n</span> 均为正整数）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n+(-1)^k\sqrt k}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\sum_{k=1}^n\frac1{n+(-1)^k\sqrt k}&gt;\sum_{k=1}^n\frac1{n+\sqrt k}\ge\sum_{k=1}^n\frac1{n+\sqrt n}=\frac n{n+\sqrt n}.</span> 而 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac n{n+\sqrt n}=1\Longrightarrow</span> 原式 <span class="tex-math">\ge1</span>。同理，原式 <span class="tex-math">\le1</span>，故原式 <span class="tex-math">=1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\bigl(1+\ln(2x+1)\bigr)^{\frac1{\sin x}}</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to0}(1+2x)^{1/x}=\left[\lim_{x\to0}(1+2x)^{1/(2x)}\right]^2=e^2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\sqrt[n]{x+1}-1}x</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to0}\frac{\frac1nx+1-1}x=\frac1n</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\bigl((n+\ln n)^\alpha-n^\alpha\bigr)</span>（<span class="tex-math">\alpha\in(0,1)</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}n^\alpha\left[\left(1+\frac{\ln n}n\right)^\alpha-1\right]
=\lim_{n\to\infty}n^\alpha\cdot\frac{\alpha\ln n}n
=\lim_{n\to\infty}\frac{\alpha\ln n}{n^{1-\alpha}}\\
&amp;=\lim_{x\to+\infty}\frac{\alpha\ln x}{x^{1-\alpha}}
=\lim_{x\to+\infty}\frac{\alpha/x}{(1-\alpha)x^{-\alpha}}=0.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">g(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上是单调函数，<span class="tex-math">f(x)=\sin g(x)</span>。求证：<span class="tex-math">f(x)</span> 在任意点 <span class="tex-math">x_0</span> 的左右极限都存在。</p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">g</span> 单调递增，递减情形可考虑 <span class="tex-math">-g</span>。</p>
<p>任取 <span class="tex-math">a&lt;x_0</span>，集合 <span class="tex-math">A=\{g(x)\mid a&lt;x&lt;x_0\}</span> 有上界 <span class="tex-math">g(x_0)</span>，故有上确界 <span class="tex-math">\beta</span>。<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists x_1\in(a,x_0)</span>，有 <span class="tex-math">\beta-\varepsilon&lt;g(x_1)\le\beta</span>。取 <span class="tex-math">\delta=x_0-x_1&gt;0</span>。 <span class="tex-math">\forall0&lt;x_0-x&lt;\delta</span>，有 <span class="tex-math">x_1&lt;x&lt;x_0</span>， <span class="tex-math tex-display">\beta-\varepsilon&lt;g(x_1)\le g(x)\le\beta,\quad\text{即 }|g(x)-\beta|&lt;\varepsilon.</span> 因此 <span class="tex-math">g(x_0^-)=\beta</span>。同理 <span class="tex-math">g(x_0^+)</span> 也存在。</p>
<p>由 <span class="tex-math">\sin</span> 连续，单侧极限与连续函数的复合 <span class="tex-math">\Longrightarrow f(x_0^-)=\sin g(x_0^-)</span>，<span class="tex-math">f(x_0^+)=\sin g(x_0^+)</span> 存在。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设数列 <span class="tex-math">\{a_n\}</span> 收敛于 <span class="tex-math">a</span>，且相邻两项之差为整数。求证：从某项开始都有 <span class="tex-math">a_n=a</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N&gt;0</span>，<span class="tex-math">\forall n&gt;N</span>，有 <span class="tex-math">|a_n-a|&lt;\varepsilon</span>。于是 <span class="tex-math">\forall n_1,n_2&gt;N</span>， <span class="tex-math tex-display">|a_{n_1}-a|&lt;\varepsilon,\quad |a_{n_2}-a|&lt;\varepsilon\Longrightarrow |a_{n_1}-a_{n_2}|\le|a_{n_1}-a|+|a_{n_2}-a|&lt;2\varepsilon.</span> 取 <span class="tex-math">\varepsilon=\dfrac12</span>，则 <span class="tex-math">|a_{n_1}-a_{n_2}|&lt;1</span>，而 <span class="tex-math">a_{n_1}-a_{n_2}</span> 为整数，故 <span class="tex-math">a_{n_1}=a_{n_2}</span>，即 <span class="tex-math">\forall n&gt;N</span>，有 <span class="tex-math">a_n=C</span>（常数）。 故 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=C\Longrightarrow a=C</span>，因此 <span class="tex-math">\exists N&gt;0</span>，<span class="tex-math">\forall n&gt;N</span>，有 <span class="tex-math">a_n=a</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">a_1=1</span>，<span class="tex-math">\displaystyle a_{n+1}=1+\frac2{a_n}</span>（<span class="tex-math">n\in\mathbb N^*</span>）。求证：<span class="tex-math">\{a_n\}</span> 收敛，并求其极限。</p>
<p><strong>【解答】</strong> (1) ① <span class="tex-math">a_1\ge1</span>。② 假设 <span class="tex-math">a_k\ge1</span>，则 <span class="tex-math">a_{k+1}=1+\dfrac2{a_k}\ge1</span>。因此 <span class="tex-math">a_n\ge1</span>，<span class="tex-math">\forall n</span>，故 <span class="tex-math">\displaystyle a_n=1+\frac2{a_{n-1}}\le3</span>。</p>
<p><span class="tex-math tex-display">a_{n+1}-a_n=\frac2{a_n}-\frac2{a_{n-1}}=\frac{2(a_{n-1}-a_n)}{a_na_{n-1}}.</span> 所以 <span class="tex-math">a_{n+1}-a_n</span> 与 <span class="tex-math">a_{n-1}-a_{n-2}</span> 同号，故 <span class="tex-math">a_{2k-1}&lt;a_{2k}</span>，<span class="tex-math">a_{2k}&gt;a_{2k+1}</span>。 <span class="tex-math tex-display">a_n-a_{n-2}=\frac2{a_{n-1}}-\frac2{a_{n-3}}=\frac{2(a_{n-3}-a_{n-1})}{a_{n-1}a_{n-3}}.</span> 所以 <span class="tex-math">a_n-a_{n-2}</span> 与 <span class="tex-math">a_{n-3}-a_{n-1}</span> 同号，故 <span class="tex-math">a_n-a_{n-2}</span> 与 <span class="tex-math">a_{n-2}-a_{n-4}</span> 同号。 而 <span class="tex-math">a_1=1</span>，<span class="tex-math">a_2=3</span>，<span class="tex-math">a_3=\dfrac53</span>，<span class="tex-math">a_4=\dfrac{11}5</span>，故 <span class="tex-math">a_1&lt;a_3</span>，<span class="tex-math">a_2&gt;a_4</span>。 因此 <span class="tex-math">a_{2k-1}&lt;a_{2k+1}</span>，<span class="tex-math">a_{2k}&gt;a_{2k+2}</span>，即 <span class="tex-math">\{a_{2k-1}\}</span> 单调递增，<span class="tex-math">\{a_{2k}\}</span> 单调递减。单调有界，所以两个子列都收敛。</p>
<p>(2) 由递推式，<span class="tex-math">a_{n+2}=\dfrac{3a_n+2}{a_n+2}</span>，于是 <span class="tex-math tex-display">|a_{n+2}-2|=\frac{|a_n-2|}{a_n+2}\le \tfrac13|a_n-2|.</span> 分别迭代可知奇、偶两个子列都趋于 <span class="tex-math">2</span>，故 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=2</span>（亦可在 <span class="tex-math">a=1+\dfrac2a</span> 中解得 <span class="tex-math">a=2</span>）。</p>
</dd>
</dl>
</div>
