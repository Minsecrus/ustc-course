---
title: "2022 年秋季学期数学分析 B3 期中试卷"
---

# 2022 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2022-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2022-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\mathbb N</span> 为正整数集合，<span class="tex-math">\mathbb Z</span> 为整数集合，<span class="tex-math">\mathbb Q</span> 为有理数集合，<span class="tex-math">\mathbb R</span> 为实数集合。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）求极限 <span class="tex-math">\displaystyle\lim_{x\to0}x^2\sin\frac1{x^2}</span> 并用 <span class="tex-math">\epsilon-\delta</span> 语言写出详细过程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）直接写出集合 <span class="tex-math">(0,1)</span> 的可数开覆盖，它没有有限子覆盖。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\varphi:\mathbb N\to\mathbb N</span> 为单射。求极限 <span class="tex-math">\lim\limits_{n\to+\infty}\varphi(n)</span> 并说明理由。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">f</span> 为开区间 <span class="tex-math">I</span> 上的单调增函数并且 <span class="tex-math">f(I)</span> 也是开区间。证明 <span class="tex-math">f</span> 连续。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">[a,b]</span> 为紧致区间。证明：存在由 <span class="tex-math">[a,b]</span> 上的多项式构成的可数集合 <span class="tex-math">\mathcal P</span>，对于任意 <span class="tex-math">[a,b]</span> 上的实值连续函数 <span class="tex-math">f</span>，成立 <span class="tex-math tex-display">\inf\left\{\sup_{x\in[a,b]}|f(x)-Q(x)|:Q\in\mathcal P\right\}=0.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb R</span> 的不可数子集，设函数列 <span class="tex-math">\{f_k\}_{k=1}^{\infty}</span> 满足：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>（逐点有界）对任意 <span class="tex-math">x\in D</span>，存在实数 <span class="tex-math">M(x)</span> 使得 <span class="tex-math">\sup_{k\in\mathbb N}|f_k(x)|\le M(x)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>（逐点等度连续）对于任意 <span class="tex-math">x\in D</span> 与任意 <span class="tex-math">\epsilon&gt;0</span>，存在与 <span class="tex-math">x</span> 和 <span class="tex-math">\epsilon</span> 都有关系的 <span class="tex-math">\delta&gt;0</span>，使得对于所有 <span class="tex-math">k</span> 和 <span class="tex-math">D</span> 中与 <span class="tex-math">x</span> 距离小于 <span class="tex-math">\delta</span> 的 <span class="tex-math">y</span>，都有 <span class="tex-math">|f_k(y)-f_k(x)|&lt;\epsilon</span>。</p>
</dd>
</dl>
<p>证明如下两个结论：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">D</span> 有可数稠密子集 <span class="tex-math">E</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>存在 <span class="tex-math">\{f_k\}</span> 的子列 <span class="tex-math">\{f_{n_k}\}</span> 在 <span class="tex-math">D</span> 上逐点收敛。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb R</span> 上的 <span class="tex-math">2\pi</span> 周期、实值连续函数，它的傅立叶级数为 <span class="tex-math tex-display">\frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos nx+b_n\sin nx\bigr).</span> 称实数列 <span class="tex-math">\{x_n\}</span> 速降，是指对于任意 <span class="tex-math">A&gt;0</span>，都有 <span class="tex-math tex-display">\lim_{n\to\infty}n^Ax_n=0.</span> 证明：<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上任意次连续可微当且仅当 <span class="tex-math">\{a_n\}</span> 与 <span class="tex-math">\{b_n\}</span> 均为速降数列。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">1</span> 是实直线上函数 <span class="tex-math">(x)</span> 的周期，且 <span class="tex-math">(x)</span> 还满足 <span class="tex-math tex-display">(x):=\begin{cases}x&amp;\text{if }-1/2&lt;x&lt;1/2;\\0&amp;\text{if }x=1/2.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对于 <span class="tex-math">k\in\mathbb N</span>，求函数 <span class="tex-math">(kx)</span> 的不连续点集合并求它在每个不连续点处的左右极限。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathcal O</span> 为所有奇整数的集合。证明黎曼函数 <span class="tex-math tex-display">R(x)=\sum_{n=1}^{\infty}\frac{(nx)}{n^2}</span> 的不连续点集合恰为 <span class="tex-math">D:=\left\{\dfrac p{2k}:k\in\mathbb N,\ p\in\mathcal O\right\}</span>，并求它在每个不连续点处的跳跃。</p>
<p><strong>提示：</strong><span class="tex-math">1+\dfrac19+\dfrac1{25}+\cdots=\dfrac{\pi^2}8</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
