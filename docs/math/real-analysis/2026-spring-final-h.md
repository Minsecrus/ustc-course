---
title: "2026 年春季学期实分析（H）期末试卷"
---

# 2026 年春季学期实分析（H）期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2026-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2026-spring-final-h/2026-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">F : [a, b] \to \mathbb{R}</span>。若 <span class="tex-math">F'(x)</span> 几乎处处存在，且 <span class="tex-math">F' \in L^1([a, b])</span>，是否必然有 <span class="tex-math tex-display">F(x) = F(a) + \int_a^x F'(t)\,\mathrm{d}t, \qquad x \in [a, b]?</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">E \subset \mathbb{R}^n</span> 为 Lebesgue 可测集，且 <span class="tex-math">1 \le p &lt; q \le \infty</span>。讨论 <span class="tex-math">L^p(E)</span> 与 <span class="tex-math">L^q(E)</span> 之间的包含关系。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）记 <span class="tex-math">\mathcal{R}[0, 1]</span> 为 <span class="tex-math">[0, 1]</span> 上所有 Riemann 可积函数构成的空间。在 <span class="tex-math">\mathcal{R}[0, 1]</span> 上定义 <span class="tex-math tex-display">\|f\|_2 = \left(\int_0^1 |f(x)|^2 \,\mathrm{d}x\right)^{1/2}.</span> 严格地说，我们把几乎处处相等的函数视为同一个元素。证明：<span class="tex-math">\mathcal{R}[0, 1]</span> 在 <span class="tex-math">\|\cdot\|_2</span> 范数下不是完备空间。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f : [a, b] \to \mathbb{R}</span> 为单调增加函数。记 <span class="tex-math tex-display">E_\infty = \{x \in (a, b) : f'(x) = +\infty\},</span> 其中导数允许取扩展实数值。利用 Vitali 覆盖定理证明： <span class="tex-math tex-display">m(E_\infty) = 0.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">I = [\alpha, \beta]</span>，<span class="tex-math">J = [a, b]</span> 为闭区间。记 <span class="tex-math">AC(I)</span> 为 <span class="tex-math">I</span> 上的绝对连续函数全体。设 <span class="tex-math">g \in AC(I)</span>，<span class="tex-math">f \in AC(J)</span>，并且复合函数 <span class="tex-math">f \circ g</span> 在 <span class="tex-math">I</span> 上有定义，即 <span class="tex-math tex-display">g(I) \subset J.</span> 是否必有 <span class="tex-math tex-display">f \circ g \in AC(I)?</span> 请证明或给出反例。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设非负函数 <span class="tex-math">f \in L^1_{\mathrm{loc}}(\mathbb{R})</span>，并由 <span class="tex-math">f</span> 定义绝对连续测度 <span class="tex-math">\mu</span>，即 <span class="tex-math tex-display">\mathrm{d}\mu = f \,\mathrm{d}x.</span> 也就是说，对任意可测集 <span class="tex-math">A \subset \mathbb{R}</span>，有 <span class="tex-math tex-display">\mu(A) = \int_A f(t) \,\mathrm{d}t.</span> 设 <span class="tex-math">x \in \mathbb{R}</span> 是 <span class="tex-math">f</span> 的一个 Lebesgue 点，即 <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{1}{2r} \int_{x-r}^{x+r} |f(t) - f(x)| \,\mathrm{d}t = 0.</span> 证明： <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{\mu((x - r, x + r))}{2r} = f(x).</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">E \subset \mathbb{R}^2</span> 为可测集，且 <span class="tex-math tex-display">0 &lt; |E| &lt; \infty.</span> 对 <span class="tex-math">x \in \mathbb{R}</span>，定义垂直切片 <span class="tex-math tex-display">E_x = \{y \in \mathbb{R}: (x, y) \in E\}.</span> 设 <span class="tex-math tex-display">A(t) = |\{x \in \mathbb{R}: |E_x| &gt; t\}|.</span> 证明： <span class="tex-math tex-display">|E| = \int_0^\infty A(t) \,\mathrm{d}t.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">(X, \mathcal{A}, \mu)</span> 是一个测度空间，<span class="tex-math">\{f_n\}_{n=1}^\infty</span> 是一列非负可测函数， <span class="tex-math tex-display">f_n : X \to [0, \infty],</span> 并且满足 <span class="tex-math tex-display">\sum_{n=1}^\infty \int_X f_n \,\mathrm{d}\mu &lt; \infty.</span> 设 <span class="tex-math">\{h_N\}_{N=1}^\infty</span> 是一列非负可测函数，满足 <span class="tex-math tex-display">h_N(x) \le \sum_{n=N}^\infty f_n(x) \quad \text{for a.e. } x \in X,</span> 并且 <span class="tex-math tex-display">h_N(x) \to h(x) \quad \text{for a.e. } x \in X.</span> 证明 <span class="tex-math tex-display">h = 0 \quad \text{a.e.}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">1 \le p &lt; \infty</span>。在 <span class="tex-math">[0, 1]</span> 上构造一列函数 <span class="tex-math">\{f_n\}</span>，使得 <span class="tex-math tex-display">f_n \to 0 \quad \text{a.e.},</span> 但 <span class="tex-math tex-display">\|f_n\|_{L^p([0, 1])} \nrightarrow 0.</span> 进一步构造例子使得 <span class="tex-math tex-display">\|f_n\|_{L^p([0, 1])} \to \infty.</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">(X, \Gamma, \mu)</span> 为测度空间。设 <span class="tex-math">\{E_n\}_{n=1}^\infty \subset \Gamma</span>，且 <span class="tex-math tex-display">\sum_{n=1}^\infty \mu(E_n) &lt; \infty.</span> 证明：几乎每个点 <span class="tex-math">x \in X</span> 至多属于有限多个 <span class="tex-math">E_n</span>。</p>
</dd>
</dl>
</div>
