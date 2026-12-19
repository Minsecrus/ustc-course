---
title: "2020 年秋季学期高等概率论期中试卷"
---

# 2020 年秋季学期高等概率论期中试卷

<div class="exam-links">

[下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2020-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">f</span> be a mapping between two measurable spaces <span class="tex-math">(\Omega, \mathcal{F})</span> and <span class="tex-math">(\mathbb{R}, \mathcal{B})</span>. Show that if <span class="tex-math">\mathcal{A}</span> generates the <span class="tex-math">\sigma</span>-field <span class="tex-math">\mathcal{B}</span>, then <span class="tex-math">f^{-1}\mathcal{A} = \{f^{-1}A; A \in \mathcal{A}\}</span> generates the <span class="tex-math">\sigma</span>-field <span class="tex-math">f^{-1}\mathcal{B}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">\mu</span> be a finite measure on <span class="tex-math">(\mathbb{R}, \mathcal{R})</span> and <span class="tex-math">F(x) = \mu((-\infty, x])</span>. Show that <span class="tex-math tex-display">\int (F(x+c) - F(x))\,\mathrm{d}x = c\mu(\mathbb{R}).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">X_1, X_2, \ldots</span> be uncorrelated with <span class="tex-math">EX_n = \mu_n</span> and <span class="tex-math">\operatorname{var}(X_n)/n \to 0</span> as <span class="tex-math">n \to \infty</span>. Let <span class="tex-math">S_n = X_1 + \cdots + X_n</span> and <span class="tex-math">\nu_n = ES_n/n</span>. Show that as <span class="tex-math">n \to \infty</span>, <span class="tex-math">S_n/n - \nu_n \to 0</span> in <span class="tex-math">L^2</span> and in probability.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">X_1, X_2, \ldots</span> be independent Poisson random variables with <span class="tex-math">EX_n = \lambda_n \in (0, \infty)</span>, and let <span class="tex-math">S_n = X_1 + \cdots + X_n</span>. Show that if <span class="tex-math">\sum_n \lambda_n = \infty</span>, then as <span class="tex-math">n \to \infty</span>, <span class="tex-math">S_n/ES_n \to 1</span> a.s.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15 points) Suppose the <span class="tex-math">n</span>th light bulb burns for an amount of time <span class="tex-math">X_n</span> and then remains burned out for time <span class="tex-math">Y_n</span> before being replaced. Suppose the <span class="tex-math">X_n, Y_n</span> are positive and independent with the <span class="tex-math">X</span>’s having the common distribution <span class="tex-math">F</span> and the <span class="tex-math">Y</span>’s having the common distribution <span class="tex-math">G</span>, both of which have finite mean. Let <span class="tex-math">R_t</span> be the amount of time in <span class="tex-math">[0, t]</span> that we have a working light bulb. Show that as <span class="tex-math">t \to \infty</span>, <span class="tex-math">R_t/t \to EX_1/(EX_1 + EY_1)</span> a.s.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20 points) Let <span class="tex-math">X, X_1, X_2, \ldots</span> be a sequence of i.i.d. random variables and let <span class="tex-math">B</span> be a Borel set in <span class="tex-math">\mathbb{R}</span> such that <span class="tex-math">0 &lt; P(X \in B) &lt; 1</span>. Define <span class="tex-math">N</span> to be the first index <span class="tex-math">n</span> such that <span class="tex-math">X_n \in B</span> if there is at least one such index, and <span class="tex-math">N = \infty</span> if there is no such index. Then for any <span class="tex-math">\omega \in \Omega</span> such that <span class="tex-math">N(\omega) &lt; \infty</span>, define that <span class="tex-math">X_N(\omega) = X_{N(\omega)}(\omega)</span>. First show that <span class="tex-math">N &lt; \infty</span> a.s. Then show that <span class="tex-math">X_N</span> has the same distribution as <span class="tex-math">X</span> conditioned to belong to <span class="tex-math">B</span>, that is, for any Borel set <span class="tex-math">B'</span> in <span class="tex-math">\mathbb{R}</span> such that <span class="tex-math">B' \subset B</span>, <span class="tex-math tex-display">P(X_N \in B') = P(X \in B' \mid X \in B) = \frac{P(X \in B')}{P(X \in B)}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">X_1, X_2, \ldots</span> be a sequence of independent random variables in <span class="tex-math">L^2</span>. Recall that the metric space <span class="tex-math">L^2</span> is complete. Show that <span class="tex-math">\sum_n X_n</span> converges in <span class="tex-math">L^2</span> if and only if <span class="tex-math">\sum_n EX_n</span> and <span class="tex-math">\sum_n \operatorname{var}(X_n)</span> both converge.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(10 points) Construct a sequence of independent random variables <span class="tex-math">X_1, X_2, \ldots</span> in <span class="tex-math">L^2</span>, such that <span class="tex-math">\sum_n X_n</span> converges in <span class="tex-math">L^2</span> but not a.s. <span class="exam-errata">（勘误：原题有误：对于独立随机变量列，由第 7 题可知若 <span class="tex-math">\sum_n X_n</span> 在 <span class="tex-math">L^2</span> 中收敛，则 <span class="tex-math">\sum_n EX_n</span> 与 <span class="tex-math">\sum_n \operatorname{var}(X_n)</span> 均收敛，再由 Kolmogorov 双级数定理必有 <span class="tex-math">\sum_n X_n</span> 几乎处处收敛，故不存在满足条件的例子；疑为将“不相关”误写为“独立”，或将 <span class="tex-math">L^2</span> 收敛与 a.s. 收敛写反）</span></p>
</dd>
</dl>
</div>
