---
title: "2011 年秋季学期数学分析 B1 第一次测试试卷及参考解答"
---

# 2011 年秋季学期数学分析 B1 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-test1) / [答案](/math/mathematical-analysis-b1/2011-fall-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test1-with-answers.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-test1/2011-fall-test1.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）用数列极限的定义证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{n}{2n+\sin n}=\frac12</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists n_0=\left[\dfrac1{4\varepsilon}+\dfrac12\right]+1</span>，<span class="tex-math">\forall n&gt;n_0</span>，有 <span class="tex-math tex-display">\left|\frac n{2n+\sin n}-\frac12\right|
=\frac{\frac12|\sin n|}{2n+\sin n}
\le\frac1{2(2n-1)}&lt;\varepsilon.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x&gt;0</span> 有定义，请叙述极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在且有限的 Cauchy 收敛准则。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在且有限的充要条件是：<span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists X_0&gt;0</span>，<span class="tex-math">\forall x_1,x_2&gt;X_0</span>，有 <span class="tex-math">|f(x_1)-f(x_2)|&lt;\varepsilon</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（40 分，每小题 10 分）求下列极限（其中 <span class="tex-math">n</span> 均为正整数）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}n^{\frac32}\left(\sqrt{n+\sin\frac1n}-\sqrt n\right)</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{n\to\infty}n^{3/2}\frac{\sin\frac1n}{\sqrt{n+\sin\frac1n}+\sqrt n}=\lim_{n\to\infty}n^{3/2}\frac{1/n}{2\sqrt n}=\frac12</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1}\frac{x^3-x^2+2x-2}{x^2-1}</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to1}\frac{x^2(x-1)+2(x-1)}{(x+1)(x-1)}=\lim_{x\to1}\frac{x^2+2}{x+1}=\frac32</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}(2^n+3^n)^{\frac1n}</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">3\le(2^n+3^n)^{1/n}=3\bigl(1+(2/3)^n\bigr)^{1/n}\le3\cdot2^{1/n}\to3</span>，由夹逼准则，极限为 <span class="tex-math">3</span>。</p>
<p>（一般地，对任意 <span class="tex-math">x\ge0</span> 有 <span class="tex-math">\displaystyle\lim_{n\to\infty}(1+x^n)^{1/n}=\max\{1,x\}</span>。）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}(2-\cos x)^{\frac1{x^2}}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to0}\left(1+\frac12x^2\right)^{1/x^2}=\sqrt{\lim_{x\to0}\left(1+\frac{x^2}2\right)^{2/x^2}}=\sqrt{\mathrm{e}}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设正数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_{n+1}\le ba_n</span>，<span class="tex-math">n=1,2,\cdots</span>，其中 <span class="tex-math">0&lt;b&lt;1</span>。求证：数列 <span class="tex-math">\displaystyle S_n=\sum_{k=1}^n a_k</span> 收敛。</p>
<p><strong>【解答】</strong> 由递推得 <span class="tex-math">a_n\le b^{n-1}a_1</span>。于是 <span class="tex-math tex-display">\left.\begin{gathered}
S_n\nearrow\quad\text{（单调）},\\
S_n\le\sum_{k=1}^n b^{k-1}a_1=a_1\frac{1-b^n}{1-b}&lt;\frac{a_1}{1-b}\quad\text{（有界）}
\end{gathered}\right\}\Longrightarrow\text{收敛}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">a_1=1</span>，<span class="tex-math">\displaystyle a_{n+1}=\frac{a_n+\sin a_n}{2}</span>，<span class="tex-math">n=1,2,\cdots</span>。讨论数列 <span class="tex-math">\{a_n\}</span> 的收敛性和极限。</p>
<p><strong>【解答】</strong> 由递推式可归纳得 <span class="tex-math">0&lt;a_n\le1</span>，故 <span class="tex-math tex-display">a_{n+1}&lt;\frac{a_n+a_n}2=a_n.</span> 因此 <span class="tex-math">a_n\downarrow</span>（单调），<span class="tex-math">a_n&gt;0</span>（有界），所以收敛。设 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=A</span>，则 <span class="tex-math tex-display">A=\frac{A+\sin A}2\Longrightarrow A=\sin A\Longrightarrow A=0.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">E</span> 是非空有上界的数集，且它的上确界 <span class="tex-math">a</span> 不在 <span class="tex-math">E</span> 中。求证：<span class="tex-math">E</span> 中存在数列 <span class="tex-math">\{x_n\}</span> 严格递增趋于 <span class="tex-math">E</span> 的上确界。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">x_1\in E</span>。已知 <span class="tex-math">x_n\in E</span> 时，由 <span class="tex-math">a\notin E</span> 知 <span class="tex-math">x_n&lt;a</span>，故 <span class="tex-math">\max\{x_n,a-1/(n+1)\}&lt;a</span>，由上确界的性质可选 <span class="tex-math">x_{n+1}\in E</span> 严格大于这个最大值。所得数列 <span class="tex-math">\{x_n\}\subset E</span> 严格递增，且 <span class="tex-math">a-1/n&lt;x_n&lt;a</span> 对 <span class="tex-math">n\ge2</span> 成立，故 <span class="tex-math">x_n\to a</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 是定义在实轴 <span class="tex-math">\mathbb{R}</span> 上的函数且对任意 <span class="tex-math">x,y</span> 有 <span class="tex-math tex-display">|xf(y)-yf(x)|\le M|x|+M|y|,</span> 其中 <span class="tex-math">M&gt;0</span>。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}\frac{f(x)}x</span> 收敛；</p>
<p><strong>【解答】</strong> 对任意非零 <span class="tex-math">x,y</span>，用 <span class="tex-math">|xy|</span> 除题设不等式，得 <span class="tex-math tex-display">\left|\frac{f(x)}x-\frac{f(y)}y\right|\le M\left|\frac1y\right|+M\left|\frac1x\right|.</span> <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists X_0=\dfrac{2M}\varepsilon</span>，<span class="tex-math">\forall|x|,|y|&gt;X_0</span>，有 <span class="tex-math tex-display">\left|\frac{f(x)}x-\frac{f(y)}y\right|\le M\left(\left|\frac1x\right|+\left|\frac1y\right|\right)&lt;\frac{2M}{X_0}=\varepsilon.</span> 由 Cauchy 收敛准则，<span class="tex-math">\displaystyle\lim_{x\to\infty}\frac{f(x)}x</span> 收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在常数 <span class="tex-math">a</span> 使得对任意 <span class="tex-math">x</span>，有 <span class="tex-math">|f(x)-ax|\le M</span>。</p>
<p><strong>【解答】</strong> 由第 (1) 问，取有限极限 <span class="tex-math">\displaystyle a=\lim_{y\to+\infty}\frac{f(y)}y</span>。固定任意实数 <span class="tex-math">x</span>（包括 <span class="tex-math">0</span>），在原不等式中取 <span class="tex-math">y&gt;0</span> 并除以 <span class="tex-math">y</span>，得 <span class="tex-math tex-display">\left|x\frac{f(y)}y-f(x)\right|\le M\left(1+\frac{|x|}y\right).</span> 令 <span class="tex-math">y\to+\infty</span>，由极限的保号性即得 <span class="tex-math">|f(x)-ax|\le M</span>。</p>
<p>（若另有 <span class="tex-math">a'</span> 也满足结论，则 <span class="tex-math">|(a-a')x|\le2M</span> 对所有 <span class="tex-math">x</span> 成立，因而 <span class="tex-math">a=a'</span>。）</p>
</dd>
</dl>
</dd>
</dl>
</div>
