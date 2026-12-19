---
title: "2021 年春季学期实分析（H）期中试卷"
---

# 2021 年春季学期实分析（H）期中试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2021-spring-midterm-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2021-spring-midterm-h/2021-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>叙述 <span class="tex-math">\mathbb{R}^n</span> 中 Lebesgue 可测集的定义。（15分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>叙述 <span class="tex-math">\mathbb{R}^n</span> 中的 Fatou 引理和 Lebesgue 控制收敛定理，并用 Fatou 引理证明 Lebesgue 控制收敛定理。（15分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">E \subset \mathbb{R}</span> 是 Lebesgue 可测的，且满足 <span class="tex-math">m(E) &lt; \infty</span>，记 <span class="tex-math">L(E, \mathbb{R})</span> 为 <span class="tex-math">E</span> 上全体几乎处处有限的可测函数模去几乎处处相等所构成的等价类，对任意的 <span class="tex-math">f, g \in L(E, \mathbb{R}^n)</span><span class="exam-errata">（勘误：前文记号为 <span class="tex-math">L(E, \mathbb{R})</span>，此处作 <span class="tex-math">L(E, \mathbb{R}^n)</span>）</span>，定义（20分） <span class="tex-math tex-display">d(f, g) = \int_E \frac{|f - g|}{1 + |f - g|} \,\mathrm{d}x</span> 试证明：<span class="tex-math">f_n, f \in L(E, \mathbb{R})</span>，则 <span class="tex-math">f_n</span> 依测度收敛到 <span class="tex-math">f</span> 当且仅当 <span class="tex-math tex-display">\lim_{n\to\infty} d(f_n, f) = 0</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">f</span> 为 <span class="tex-math">(0,1)</span> 上可积的实值函数，且满足 <span class="tex-math">\lim_{x\to 1^-} f(x) = A \in \mathbb{R}</span>，试证明：（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty} \int_0^1 f(x) x^n \,\mathrm{d}x = 0</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty} n \int_0^1 f(x) x^n \,\mathrm{d}x = A</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>用换元 <span class="tex-math">x = \alpha t</span> 计算<span class="exam-errata">（勘误：下式极限变量原文印作 <span class="tex-math">a</span>，应为 <span class="tex-math">\alpha</span>）</span>（10分） <span class="tex-math tex-display">\lim_{a \to 0^+} \int_0^\alpha \frac{\,\mathrm{d}x}{\sqrt{\cos x - \cos \alpha}}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbb{Q}= \{r_n\}</span> 为所有有理数，考虑 <span class="tex-math">f : \mathbb{R}\to [0, +\infty]</span> 由下定义：（10分） <span class="tex-math tex-display">f(x) = \begin{cases}
    \displaystyle\sum_{k=1}^\infty \frac{1}{4^k |x - r_k|}, &amp; x \notin \mathbb{Q}, \\
    \infty, &amp; x \in \mathbb{Q}.
  \end{cases}</span> 试证明：<span class="tex-math">m(\{x \in \mathbb{R}: f(x) &gt; 1\}) &lt; \infty</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">G</span> 为 <span class="tex-math">\mathbb{R}</span> 的真子群（相对于加法），且 <span class="tex-math">G</span> 是 Lebesgue 可测的，用 Steinhaus 定理证明 <span class="tex-math">m(G) = 0</span>。（10分）</p>
</dd>
</dl>
</div>
