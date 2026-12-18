---
title: "2012 年秋季学期数学分析 B1 第一次测试试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test1) / [答案](/math/mathematical-analysis-b1/2012-fall-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test1-with-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test1/2012-fall-test1.tex) · [🗂️ 原合集（第 11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分，每小题 5 分）判断下列命题的真伪，并说明理由。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在无穷多个 <span class="tex-math">n</span>，使得 <span class="tex-math">|a_n-a|&lt;\varepsilon</span>，则数列 <span class="tex-math">\{a_n\}</span> 收敛于 <span class="tex-math">a</span>；</p>
<p><strong>【解答】</strong> 伪（<span class="tex-math">\times</span>）。反例：<span class="tex-math">a_n=(-1)^n</span>，<span class="tex-math">a=1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若对任意 <span class="tex-math">\varepsilon&gt;0</span>，存在正整数 <span class="tex-math">N</span>，当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">|a_n-a_N|&lt;\varepsilon</span>，则数列 <span class="tex-math">\{a_n\}</span> 收敛；</p>
<p><strong>【解答】</strong> 真（<span class="tex-math">\checkmark</span>）。 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N&gt;0</span>，<span class="tex-math">\forall n_1&gt;N,\ n_2&gt;N</span>， <span class="tex-math tex-display">|a_{n_1}-a_N|&lt;\frac\varepsilon 2,\quad |a_{n_2}-a_N|&lt;\frac\varepsilon 2\Longrightarrow |a_{n_1}-a_{n_2}|&lt;\varepsilon.</span> 由 Cauchy 收敛准则，<span class="tex-math">\{a_n\}</span> 收敛。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">f:[-2,2]\to[-1,1]</span> 连续，则存在 <span class="tex-math">x_0\in[-2,2]</span> 使得 <span class="tex-math">f(x_0)=x_0</span>；</p>
<p><strong>【解答】</strong> 真（<span class="tex-math">\checkmark</span>）。令 <span class="tex-math">g(x)=f(x)-x</span>，则 <span class="tex-math tex-display">g(-2)\ge-1-(-2)=1&gt;0,\qquad g(2)\le1-2=-1&lt;0.</span> 由零点定理，<span class="tex-math">\exists x_0\in[-2,2]</span>，<span class="tex-math">f(x_0)=x_0</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">f:\mathbb{R}\to\mathbb{R}</span> 一致连续，则 <span class="tex-math">f</span> 有界。</p>
<p><strong>【解答】</strong> 伪（<span class="tex-math">\times</span>）。反例：<span class="tex-math">f(x)=x</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（32 分，每小题 8 分）计算下列极限。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1+\frac1n\right)^{\frac1n}</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=1</span>。（<span class="tex-math">1\le(1+1/n)^{1/n}\le2^{1/n}\to1</span>。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(n-(n-1)\sqrt{1-\frac1n}\right)</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math tex-display">\begin{align*}
&amp;=\lim_{n\to\infty}\left(n-\frac{(n-1)^{3/2}}{\sqrt n}\right)
=\lim_{n\to\infty}n\left[1-\left(1-\frac1n\right)^{3/2}\right]\\
&amp;=\lim_{n\to\infty}n\left[1-\left(1-\frac3{2n}\right)\right]=\frac32.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{x+3}{x+1}\right)^{2x}</span>；</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to+\infty}\left[\left(1+\frac2{x+1}\right)^{(x+1)/2}\right]^4\bigg/\left(1+\frac2{x+1}\right)^2=\mathrm{e}^4</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\tan x(\sqrt{1+\sin x}-1)}{1-\cos(\sin x)}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to0}\frac{\tan x\cdot\frac12\sin x}{\frac12\sin^2x}=\lim_{x\to0}\frac1{\cos x}=1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\displaystyle f(x)=\lim_{n\to\infty}\frac{1+x^2\mathrm{e}^{nx}}{x+\mathrm{e}^{nx}}</span>。求 <span class="tex-math">f(x)</span>，并研究其连续性。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\displaystyle f(x)=\lim_{nx\to+\infty}\frac{1+x^2\mathrm{e}^{nx}}{x+\mathrm{e}^{nx}}=x^2</span>； 当 <span class="tex-math">x=0</span> 时，<span class="tex-math">f(x)=1</span>； 当 <span class="tex-math">x&lt;0</span> 时，<span class="tex-math">\displaystyle f(x)=\lim_{nx\to-\infty}\frac{1+x^2\mathrm{e}^{nx}}{x+\mathrm{e}^{nx}}=\frac1x</span>。 <span class="tex-math tex-display">f(x)=\begin{cases}x^2,&amp;x&gt;0,\\1,&amp;x=0,\\1/x,&amp;x&lt;0.\end{cases}</span> 而 <span class="tex-math">\displaystyle\lim_{x\to0^+}f(x)=0</span>，<span class="tex-math">\displaystyle\lim_{x\to0^-}f(x)=-\infty</span>， 所以 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处不连续，其他地方连续。</p>
<p>注：点态极限按“固定自变量后分式最终有定义”理解；个别负自变量可能使某一个下标的分母为零，舍去有限项不影响该极限。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f:(0,+\infty)\to(-\infty,+\infty)</span> 满足：对任意 <span class="tex-math">x\in(0,\infty)</span>，<span class="tex-math">f(x)=f(x^2)</span>。若 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 处连续，证明 <span class="tex-math">f(x)</span> 为常值函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x)=f(x^{1/2})=f(x^{1/4})=\cdots=f(x^{1/2^n})</span>。因为 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 处连续，故 <span class="tex-math tex-display">f(x)=\lim_{n\to\infty}f(x^{1/2^n})=f\left(\lim_{n\to\infty}x^{1/2^n}\right)=f(1).</span> 因此 <span class="tex-math">f(x)\equiv f(1)</span> 为常数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\alpha&gt;1</span>，<span class="tex-math">x_1&gt;0</span>，<span class="tex-math">\displaystyle x_{n+1}=\frac{\alpha(1+x_n)}{\alpha+x_n}</span>（<span class="tex-math">n=1,2,\cdots</span>）。求 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">T(x)=\alpha(1+x)/(\alpha+x)</span>，则 <span class="tex-math">T</span> 在 <span class="tex-math">(0,\infty)</span> 上严格递增且取正值。令 <span class="tex-math">r=\sqrt{\alpha}</span>，有 <span class="tex-math">T(r)=r</span>，且 <span class="tex-math tex-display">T(x)-x=\frac{\alpha-x^2}{\alpha+x}.</span> 若 <span class="tex-math">x_1&lt;r</span>，则 <span class="tex-math">x&lt;T(x)&lt;r</span> 对所有 <span class="tex-math">0&lt;x&lt;r</span> 成立，序列递增且以 <span class="tex-math">r</span> 为上界；若 <span class="tex-math">x_1&gt;r</span>，则 <span class="tex-math">r&lt;T(x)&lt;x</span> 对所有 <span class="tex-math">x&gt;r</span> 成立，序列递减且以 <span class="tex-math">r</span> 为下界；若 <span class="tex-math">x_1=r</span> 则恒为 <span class="tex-math">r</span>。各情形下序列单调有界，且有下界 <span class="tex-math">\min\{x_1,r\}&gt;0</span>，所以极限 <span class="tex-math">L&gt;0</span> 存在。由 <span class="tex-math">T</span> 连续，<span class="tex-math">L=T(L)</span>，故 <span class="tex-math tex-display">\lim_{n\to\infty}x_n=\sqrt\alpha.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\displaystyle a_n=\sum_{k=1}^n\frac{(-1)^{k-1}}k</span>，判断数列 <span class="tex-math">\{a_n\}</span> 的收敛性。</p>
<p><strong>【解答】</strong> 收敛。由 <span class="tex-math">1/k</span> 单调递减趋于 <span class="tex-math">0</span>，按交错级数审敛法（Leibniz 定理），该数列收敛（<span class="tex-math">\{a_{2n}\}</span> 单调递增有上界，<span class="tex-math">a_{2n+1}-a_{2n}\to0</span>）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）设数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}n=0</span>，证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac1n\max_{1\le k\le n}\{a_k\}=0</span>。</p>
<p><strong>【解答】</strong> 给定 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">N</span> 使 <span class="tex-math">k&gt;N</span> 时 <span class="tex-math">|a_k|\le k\varepsilon</span>。令 <span class="tex-math">M=\max_{1\le k\le N}|a_k|</span>。对 <span class="tex-math">n&gt;N</span>， <span class="tex-math tex-display">\left|\frac1n\max_{1\le k\le n}a_k\right|
 \le \frac1n\max_{1\le k\le n}|a_k|\le\max\left\{\frac Mn,\varepsilon\right\}.</span> 先令 <span class="tex-math">n\to\infty</span>，再令 <span class="tex-math">\varepsilon\to0^+</span>，即得结论。</p>
</dd>
</dl>
</div>
