---
title: "2023 年秋季学期数学分析 B3 期中试卷"
---

# 2023 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2023-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathbb N</span> 为正整数集合，<span class="tex-math">\mathbb Q</span> 为有理数集合，<span class="tex-math">\mathbb R</span> 为实数集合。所有函数均取实值。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）证明：<span class="tex-math">\mathbb R</span> 上的函数 <span class="tex-math">f(x)=x^2\sin\dfrac1x</span> 的导函数在原点处不连续。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）设实数列 <span class="tex-math">\{x_n\}</span> 的任意子列都有收敛子列。判断 <span class="tex-math">\{x_n\}</span> 是否有界，并说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）写出集合 <span class="tex-math">[0,1]\setminus\mathbb Q</span> 的可数开覆盖，它没有有限子覆盖。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">f,g</span> 为 <span class="tex-math">\mathbb R</span> 上的 <span class="tex-math">2\pi</span> 周期函数，且在一个周期上黎曼可积。定义 <span class="tex-math">f</span> 与 <span class="tex-math">g</span> 的周期卷积 <span class="tex-math">f*g</span> 为 <span class="tex-math tex-display">f*g(x)=\int_{-\pi}^{\pi}f(x-y)g(y)\,\mathrm{d}y.</span> 称如下三角函数列 <span class="tex-math tex-display">1,\ \cos x,\ \sin x,\ \cos2x,\ \sin2x,\ \ldots,\ \cos nx,\ \sin nx,\ \ldots</span> 中元素的有限实线性组合为三角多项式。</p>
<dl class="exam-list">
<dt><span>4A</span></dt>
<dd>
<p><span class="tex-math">f</span> 与任何三角多项式的周期卷积仍为三角多项式。</p>
</dd>
<dt><span>4B</span></dt>
<dd>
<p>写出一列三角多项式 <span class="tex-math">\{K_n(x)\}_{n=1}^{\infty}</span>，对于任意 <span class="tex-math">n</span> 以及任意 <span class="tex-math">0&lt;\delta&lt;\pi</span> 成立： <span class="tex-math tex-display">\begin{cases}0\le K_n(x),\\[2pt]1=\dfrac1\pi\displaystyle\int_{-\pi}^\pi K_n(x)\,\mathrm{d}x,\\[6pt]0=\displaystyle\lim_{n\to\infty}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm{d}y.\end{cases}</span></p>
</dd>
<dt><span>4C</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上连续可微。证明：任给 <span class="tex-math">\epsilon&gt;0</span>，存在三角多项式 <span class="tex-math">T</span>，对于任意 <span class="tex-math">x\in\mathbb R</span>，成立 <span class="tex-math">|f(x)-T(x)|+|f'(x)-T'(x)|&lt;\epsilon</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\{x_n\}</span> 为 <span class="tex-math">[0,1]</span> 中的点列，<span class="tex-math">f</span> 为 <span class="tex-math">[0,1]</span> 上的连续函数。证明 <span class="tex-math tex-display">f\left(\limsup_{n\to\infty}x_n\right)\le\limsup_{n\to\infty}f(x_n)</span> 并写出使得严格的不等号成立的例子。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb R</span> 的非空子集。设 <span class="tex-math">D</span> 上的函数列 <span class="tex-math">\{f_n\}</span> 逐点收敛于 <span class="tex-math">D</span> 上的函数 <span class="tex-math">f</span>，并且对于任意 <span class="tex-math">x\in D</span> 与任意收敛于 <span class="tex-math">x</span> 的点列 <span class="tex-math">\{x_n\}\subset D</span>，成立 <span class="tex-math tex-display">\lim_{n\to\infty}f_n(x_n)=f(x).</span> 证明：<span class="tex-math">f</span> 连续。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f:[0,1]\to[0,1]</span> 单调递增。证明：存在 <span class="tex-math">0\le c\le1</span> 使得 <span class="tex-math">f(c)=c</span>。</p>
</dd>
</dl>
</div>
