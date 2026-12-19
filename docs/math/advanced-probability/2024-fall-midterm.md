---
title: "2024 年秋季学期高等概率论期中试卷"
---

# 2024 年秋季学期高等概率论期中试卷

<div class="exam-links">

[下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：满分 120 分：第 2 至 4 题每题 20 分，其余每题 15 分。）</span></p>
<dl class="exam-list">
<dt></dt>
<dd>
<p><span class="tex-math">X</span> 为一随机变量，满足 <span class="tex-math">\mathbb{E}[X^2] = 1</span>，<span class="tex-math">\mathbb{E}[|X|] \ge a &gt; 0</span>，证明对于任意的常数 <span class="tex-math">0 \le \lambda \le 1</span>，有 <span class="tex-math">\Pr(|X| \ge \lambda a) \ge (1 - \lambda)^2 a^2</span>。（15分）</p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 为两独立的随机变量，并且存在常数 <span class="tex-math">p \ge 1</span>，使得 <span class="tex-math">\mathbb{E}[|X|^p] &lt; +\infty</span>。若 <span class="tex-math">\mathbb{E}[Y] = 0</span>，证明 <span class="tex-math">\mathbb{E}[|X + Y|^p] \ge \mathbb{E}[|X|^p]</span>。（20分）</p>
</dd>
<dt></dt>
<dd>
<p>令 <span class="tex-math">1 \le p &lt; +\infty</span> 为一常数，而 <span class="tex-math">X</span> 为一非负随机变量，证明：（20分） <span class="tex-math tex-display">\mathbb{E}[X^p] &lt; +\infty \iff \sum_{n=1}^{\infty} n^{p-1} \Pr(X \ge n) &lt; +\infty</span></p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">m</span> 是 <span class="tex-math">(\mathbb{R}, \mathcal{B}(\mathbb{R}))</span> 上的勒贝格测度，而 <span class="tex-math">\mu</span> 是 <span class="tex-math">(\mathbb{R}, \mathcal{B}(\mathbb{R}))</span> 上的有限测度。定义 <span class="tex-math">F(x) = \mu((-\infty, x])</span>，证明：（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall -\infty &lt; a &lt; b &lt; +\infty</span>： <span class="tex-math tex-display">2 \int_{(a, b]} F \,\mathrm{d}\mu = F^2(b) - F^2(a) + \sum_{x \in (a, b]} \mu(\{x\})^2</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall c \in \mathbb{R}</span>： <span class="tex-math tex-display">\int_{\mathbb{R}} (F(x + c) - F(x))\, m(\,\mathrm{d}x) = c\mu(\mathbb{R})</span></p>
</dd>
</dl>
</dd>
<dt></dt>
<dd>
<p><span class="tex-math">X</span> 为一随机变量，满足 <span class="tex-math">\Pr(X &gt; t) = \mathrm{e}^{-t}</span>，<span class="tex-math">t &gt; 0</span>。对任意 <span class="tex-math">t &gt; 0</span>，计算 <span class="tex-math">\mathbb{E}[X \mid X \vee t]</span>。（15分）</p>
</dd>
<dt></dt>
<dd>
<p><span class="tex-math">X, Y</span> 为平方可积的随机变量。若对于任意的有界连续函数 <span class="tex-math">f : \mathbb{R}\to \mathbb{R}</span>，有：（15分） <span class="tex-math tex-display">\mathbb{E}[X \mid f(X)] = \mathbb{E}[Y \mid f(X)],\quad \mathbb{E}[X^2 \mid f(X)] = \mathbb{E}[Y^2 \mid f(X)]</span> 证明 <span class="tex-math">X = Y\ \mathrm{a.e.}</span>。</p>
</dd>
<dt></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{G}</span> 是 <span class="tex-math">(\Omega, \mathcal{F})</span> 上的子 <span class="tex-math">\sigma</span>-代数，<span class="tex-math">X, Y</span> 为 <span class="tex-math">(\Omega, \mathcal{F})</span> 上的实值随机变量，并且有 <span class="tex-math">X</span> 与 <span class="tex-math">\mathcal{G}</span> 独立，且 <span class="tex-math">Y</span> 关于 <span class="tex-math">\mathcal{G}</span> 可测。（15分）</p>
<p>证明对于任意 <span class="tex-math">(\mathbb{R}^2, \mathcal{B}(\mathbb{R}^2))</span> 上的有界可测函数 <span class="tex-math">f : \mathbb{R}^2 \to \mathbb{R}</span>，有 <span class="tex-math">g(y) = \mathbb{E}[f(X, y)]</span> 关于 <span class="tex-math">\mathcal{B}(\mathbb{R})</span> 可测，且： <span class="tex-math tex-display">\mathbb{E}[f(X, Y) \mid \mathcal{G}] = g(Y),\ \mathrm{a.e.}</span></p>
</dd>
</dl>
</div>
