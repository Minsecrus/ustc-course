---
title: "2021 年秋季学期高等概率论期末试卷（统计系）"
---

# 2021 年秋季学期高等概率论期末试卷（统计系）

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2021-fall-final-stat.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2021-fall-final-stat/2021-fall-final-stat.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">(\Omega, \mathcal{F})</span> 为一个可测空间，证明 <span class="tex-math">(\Omega_0, \mathcal{F}_0)</span> 也构成一个可测空间。其中 <span class="tex-math">\Omega_0 = \Omega \cup \{\Delta\}</span>，<span class="tex-math">\mathcal{F}_0 = \mathcal{F} \cup \{A \cup \{\Delta\} : A \in \mathcal{F}\}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 为相互独立的标准正态随机变量，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">X + Y</span> 与 <span class="tex-math">X - Y</span> 独立</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">E(X \mid X + Y)</span>，<span class="tex-math">E(X \mid X - Y)</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">E(X - a)^2 \ge E(E(X \mid \mathcal{F}) - a)^2 \ge (E(X) - a)^2</span>，<span class="tex-math">a \in \mathbb{R}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">E(X_I \mid S_n) = \frac{1}{n}S_n</span>，其中 <span class="tex-math">S_n = X_1 + \cdots + X_n</span>，<span class="tex-math">I</span> 为 <span class="tex-math">\{1, \ldots, n\}</span> 的均匀分布，<span class="tex-math">I</span> 与 <span class="tex-math">X_i</span>，<span class="tex-math">i = 1, 2, \ldots, n</span> 独立。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>比较 <span class="tex-math">\sum_{i=1}^n EXI(X &gt; n)</span> 和 <span class="tex-math">E(X^2)</span> 的大小 <span class="exam-errata">（勘误：原卷求和指标为 <span class="tex-math">i</span> 而示性函数中写作 <span class="tex-math">n</span>，疑为 <span class="tex-math">\sum_{i=1}^n EXI(X &gt; i)</span>（或 <span class="tex-math">\sum_{n=1}^{\infty} EXI(X &gt; n)</span>）；上述几种理解下结果均为 <span class="tex-math">\le E(X^2)</span>）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\lim_{n \to \infty} \frac{1}{n}\sum_{i=1}^n EI(X &lt; n)</span> <span class="exam-errata">（勘误：原卷求和指标为 <span class="tex-math">i</span> 而示性函数中写作 <span class="tex-math">n</span>，疑为 <span class="tex-math">EI(X &lt; i)</span>；两种理解下极限均为 <span class="tex-math">1</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \ldots, X_n</span> 为一列独立同分布随机变量，<span class="tex-math">EX_1 = 0</span>，<span class="tex-math">E(X_1^2) = 1</span>，记 <span class="tex-math tex-display">S_n = \sum_{1 \le i &lt; j \le n} X_i X_j</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{n}S_n \xrightarrow{p} 0</span> <span class="exam-errata">（勘误：原式有误：因 <span class="tex-math">E(S_n) = 0</span> 且 <span class="tex-math">\operatorname{Var}(S_n) = \binom{n}{2}</span>，有 <span class="tex-math">\operatorname{Var}(\frac{1}{n}S_n) = \frac{n-1}{2n} \to \frac{1}{2} \neq 0</span>；实际上由中心极限定理与大数定律有 <span class="tex-math">\frac{1}{n}S_n = \frac{1}{2}\big((\frac{1}{\sqrt{n}}\sum_{i=1}^n X_i)^2 - \frac{1}{n}\sum_{i=1}^n X_i^2\big) \xrightarrow{d} \frac{1}{2}(Z^2 - 1)</span>（<span class="tex-math">Z \sim N(0, 1)</span>），故第 (1) 问疑为 <span class="tex-math">\frac{1}{n^2}S_n \xrightarrow{p} 0</span>（或 <span class="tex-math">\frac{1}{n^{\alpha}}S_n \xrightarrow{p} 0</span>，<span class="tex-math">\alpha &gt; 1</span>））</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">a</span> 给定且 <span class="tex-math">0 &lt; a &lt; 1</span>，计算 <span class="tex-math">\lim_{n \to \infty} P(S_n &gt; na)</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \ldots, X_n</span> 为一列独立的随机变量，且 <span class="tex-math">P(X_i = 1) = 1 - P(X_i = 0) = \frac{1}{i}</span>，<span class="tex-math">i = 1, 2, \ldots, n</span>。<span class="tex-math">0 &lt; p &lt; 1</span>，试寻找合适的 <span class="tex-math">a, b</span>，使得 <span class="tex-math">\lim_{n \to \infty} b n^a E(p^{X_1 + \cdots + X_n}) = 1</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 有绝对连续的密度函数，随机变量 <span class="tex-math">Y</span> 与 <span class="tex-math">X</span> 独立且恒正，试问 <span class="tex-math">XY</span> 是否有绝对连续的密度函数。</p>
</dd>
</dl>
</div>
