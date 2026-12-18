---
title: "2021 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2021 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2021-fall-midterm) / [答案](/math/mathematical-analysis-a1/2021-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2021-fall-midterm/2021-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2021-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math tex-display">\lim_{x\to0}\left((1+x^2)\sin\frac1x\right).</span></p>
<p><strong>【解答】</strong> 取 <span class="tex-math">x_n=(2n\pi+\pi/2)^{-1}</span>，<span class="tex-math">y_n=(2n\pi+3\pi/2)^{-1}</span>。两列均趋于零，但 <span class="tex-math tex-display">(1+x_n^2)\sin(1/x_n)\to1,\qquad (1+y_n^2)\sin(1/y_n)\to-1.</span> 由极限的点列判据，所求极限不存在。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假设 <span class="tex-math tex-display">f(x)=\begin{cases}x^2,&amp;\mathbb R\setminus\mathbb Q;\\0,&amp;\mathbb Q.\end{cases}</span> 问 <span class="tex-math">f</span> 在哪些点可导？（说明理由）</p>
<p><strong>【解答】</strong> 在任一 <span class="tex-math">x_0\ne0</span> 处，趋于 <span class="tex-math">x_0</span> 的有理和无理序列分别给出函数值极限 <span class="tex-math">0</span> 和 <span class="tex-math">x_0^2</span>，故函数不连续，因而不可导。在 <span class="tex-math">0</span> 处， <span class="tex-math tex-display">\left|\frac{f(h)-f(0)}h\right|\le |h|\qquad(h\ne0).</span> 故仅在 <span class="tex-math">0</span> 处可导，且 <span class="tex-math">f'(0)=0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设 <span class="tex-math tex-display">a_n=|b_1-b_2|+|b_2-b_3|+\cdots+|b_{n-1}-b_n|,\quad\forall n\in\mathbb N.</span> 如果数列 <span class="tex-math">\{a_n\}_{n=1}^{\infty}</span> 有界，证明：数列 <span class="tex-math">\{b_n\}_{n=1}^{\infty}</span> 收敛。</p>
<p><strong>【解答】</strong> <span class="tex-math">a_n=\sum_{k=1}^{n-1}|b_k-b_{k+1}|</span> 单调不减且有界，故收敛，是 Cauchy 列。任给 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">N</span>，使 <span class="tex-math">m&gt;n\ge N</span> 时 <span class="tex-math tex-display">|b_m-b_n|\le\sum_{k=n}^{m-1}|b_{k+1}-b_k|=a_m-a_n&lt;\varepsilon.</span> 于是 <span class="tex-math">(b_n)</span> 是实 Cauchy 列，必收敛。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上单调递增，而且 <span class="tex-math tex-display">a&lt;f(a)&lt;f(b)&lt;b.</span> 证明：存在 <span class="tex-math">\xi\in(a,b)</span>，使得 <span class="tex-math">f(\xi)=\xi</span>。</p>
<p><strong>【解答】</strong> 置 <span class="tex-math">E=\{x\in[a,b]:f(x)\ge x\}</span>。因 <span class="tex-math">a\in E</span>，且对 <span class="tex-math">a&lt;x&lt;f(a)</span> 有 <span class="tex-math">f(x)\ge f(a)&gt;x</span>，故 <span class="tex-math">\xi=\sup E\ge f(a)&gt;a</span>。又对 <span class="tex-math">x\in E</span>，有 <span class="tex-math">x\le f(x)\le f(b)</span>，所以 <span class="tex-math">\xi\le f(b)&lt;b</span>。任取 <span class="tex-math">x\in E</span>，单调性给出 <span class="tex-math">f(\xi)\ge f(x)\ge x</span>，取上确界得 <span class="tex-math">f(\xi)\ge\xi</span>。对每个 <span class="tex-math">y\in(\xi,b]</span>，有 <span class="tex-math">y\notin E</span>，故 <span class="tex-math">f(\xi)\le f(y)&lt;y</span>；令 <span class="tex-math">y\downarrow\xi</span> 得 <span class="tex-math">f(\xi)\le\xi</span>。因此 <span class="tex-math">f(\xi)=\xi</span>，且 <span class="tex-math">\xi\in(a,b)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明函数 <span class="tex-math">\cos\sqrt x</span> 在 <span class="tex-math">[0,+\infty)</span> 一致连续。</p>
<p><strong>【解答】</strong> 由中值定理，<span class="tex-math">|\cos u-\cos v|\le|u-v|</span>；又对 <span class="tex-math">x,y\ge0</span> 有 <span class="tex-math">(\sqrt x-\sqrt y)^2\le|x-y|</span>。因此 <span class="tex-math tex-display">|\cos\sqrt x-\cos\sqrt y|\le\sqrt{|x-y|}.</span> 任给 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\varepsilon^2</span> 即满足一致连续定义。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设 <span class="tex-math tex-display">f(x)=\lim_{n\to+\infty}\frac{x^2e^{n(x-1)}+ax+b}{e^{n(x-1)}+1}.</span> 如果 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 可导，求 <span class="tex-math">a,b</span> 的值。</p>
<p><strong>【解答】</strong> 按 <span class="tex-math">x</span> 与 <span class="tex-math">1</span> 的大小， <span class="tex-math tex-display">f(x)=\begin{cases}ax+b,&amp;x&lt;1,\\(1+a+b)/2,&amp;x=1,\\x^2,&amp;x&gt;1.\end{cases}</span> 可导必连续，所以 <span class="tex-math">a+b=1</span>，此时 <span class="tex-math">f(1)=1</span>。左右导数分别为 <span class="tex-math">a</span> 和 <span class="tex-math">2</span>，故 <span class="tex-math">a=2,\ b=-1</span>。反之代入这两个值，函数在 <span class="tex-math">1</span> 连续且左右导数同为 <span class="tex-math">2</span>，确实可导。因此 <span class="tex-math">\boxed{a=2,\ b=-1}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设函数 <span class="tex-math">f:\mathbb R\to(0,+\infty)</span> 满足 <span class="tex-math tex-display">\lim_{x\to0}\left(f(x)+\frac1{f(x)}\right)=2.</span> 证明：<span class="tex-math">\lim_{x\to0}f(x)</span> 存在。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(x)&gt;0</span> 且 <span class="tex-math">f(x)+1/f(x)\to2</span>，有 <span class="tex-math">0&lt;f(x)\le3</span> 对充分接近 <span class="tex-math">0</span> 的 <span class="tex-math">x\ne0</span> 成立。因此 <span class="tex-math tex-display">0\le(f(x)-1)^2=f(x)\bigl(f(x)+1/f(x)-2\bigr)\le3\bigl(f(x)+1/f(x)-2\bigr)\to0.</span> 故 <span class="tex-math">\lim_{x\to0}f(x)=1</span>，特别地极限存在。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>假设函数 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上连续，在 <span class="tex-math">(a,b)</span> 二阶可导，且 <span class="tex-math">f(a)=f(b)=0</span>，<span class="tex-math">f\left(\frac{a+b}2\right)&gt;0</span>，证明：存在 <span class="tex-math">\xi\in(a,b)</span> 使得 <span class="tex-math">f''(\xi)&lt;0</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">m=(a+b)/2</span>。在 <span class="tex-math">[a,m]</span> 和 <span class="tex-math">[m,b]</span> 分别应用中值定理，得 <span class="tex-math">u\in(a,m)</span>、<span class="tex-math">v\in(m,b)</span>，满足 <span class="tex-math tex-display">f'(u)=\frac{f(m)}{m-a}&gt;0,\qquad f'(v)=-\frac{f(m)}{b-m}&lt;0.</span> <span class="tex-math">f'</span> 在 <span class="tex-math">[u,v]</span> 连续并在其内部可导。再对 <span class="tex-math">f'</span> 应用中值定理，得 <span class="tex-math">\xi\in(u,v)</span> 满足 <span class="tex-math">f''(\xi)=(f'(v)-f'(u))/(v-u)&lt;0</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上二阶可导，<span class="tex-math">f(0)=1</span>，<span class="tex-math">f'(0)\le1</span>，<span class="tex-math">f''(x)&lt;f(x)</span>。证明：当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f(x)&lt;e^x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">v(x)=e^x(f'(x)-f(x))</span>，则在 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math tex-display">v'(x)=e^x(f''(x)-f(x))&lt;0.</span> 由中值定理，<span class="tex-math">v</span> 严格递减。由二阶可导性，<span class="tex-math">f'</span> 在零点右连续，故 <span class="tex-math">v(x)&lt;v(0)=f'(0)-1\le0</span>。于是 <span class="tex-math tex-display">\bigl(e^{-x}f(x)\bigr)'=e^{-x}(f'(x)-f(x))&lt;0\quad(x&gt;0).</span> 再由中值定理得 <span class="tex-math">e^{-x}f(x)&lt;f(0)=1</span>，即 <span class="tex-math">f(x)&lt;e^x</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>假设 <span class="tex-math">f(x)</span> 是 <span class="tex-math">\mathbb R</span> 上的严格凸的二阶可导函数，证明：<span class="tex-math">\forall\xi\in\mathbb R</span>，<span class="tex-math">\exists x_1,x_2\in\mathbb R</span> 使得 <span class="tex-math tex-display">f'(\xi)=\frac{f(x_1)-f(x_2)}{x_1-x_2}.</span></p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">\xi\in\mathbb R</span>，设 <span class="tex-math">g(x)=f(x)-f(\xi)-f'(\xi)(x-\xi)</span>。由可导凸函数的支持线不等式，<span class="tex-math">g(x)\ge0</span> 且 <span class="tex-math">g(\xi)=0</span>。若另有 <span class="tex-math">x\ne\xi</span> 使 <span class="tex-math">g(x)=0</span>，严格凸性会使两点之间的 <span class="tex-math">g</span> 为负，矛盾。取 <span class="tex-math">u&lt;\xi&lt;v</span>，再取 <span class="tex-math">0&lt;c&lt;\min(g(u),g(v))</span>。由连续性，存在 <span class="tex-math">x_1\in(u,\xi)</span>、<span class="tex-math">x_2\in(\xi,v)</span>，使 <span class="tex-math">g(x_1)=g(x_2)=c</span>。移项即得 <span class="tex-math">[f(x_1)-f(x_2)]/(x_1-x_2)=f'(\xi)</span>。</p>
</dd>
</dl>
</div>
