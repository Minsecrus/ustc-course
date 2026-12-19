---
title: "2025 年春季学期实分析（H）期末试卷"
---

# 2025 年春季学期实分析（H）期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2025-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2025-spring-final-h/2025-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明下列等价：（10分）</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">f \in \mathrm{Lip}[a,b]</span> 且 Lipschitz 常数为 <span class="tex-math">M</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">f \in \mathrm{AC}[a,b]</span> 而且 <span class="tex-math">|f'(x)| \leqslant M,\ \mathrm{a.e.}\ x \in [a,b]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假设 <span class="tex-math">f \in L^2(0, +\infty)</span>，证明：（10分） <span class="tex-math tex-display">\lim_{n\to\infty} f(x + n) = 0, \qquad \mathrm{a.e.}\ x \in [0, +\infty).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设 <span class="tex-math">f : \mathbb{R}\to \mathbb{R}</span> 满足（10分） <span class="tex-math tex-display">f\!\left(\int_0^1 g(x) \,\mathrm{d}x\right) \leqslant \int_0^1 f(g(x)) \,\mathrm{d}x, \qquad \forall g \in L^\infty[0,1].</span> 证明：<span class="tex-math">f</span> 是凸函数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列是否正确（证明或举反例）：（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设 <span class="tex-math">f, g \in \mathrm{AC}[a,b]</span>，则 <span class="tex-math">f(x) g(x) \in \mathrm{AC}[a,b]</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>假设 <span class="tex-math">f, g \in \mathrm{AC}[a,b]</span>，而且 <span class="tex-math">g : [a,b] \to [a,b]</span>，则 <span class="tex-math">f(g(x)) \in \mathrm{AC}[a,b]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu</span> 是 <span class="tex-math">\sigma</span> 有限测度，<span class="tex-math">\nu</span> 是有限测度，而且（10分） <span class="tex-math tex-display">\nu \ll \mu, \qquad \nu \perp \mu.</span> 证明：<span class="tex-math">\nu = 0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu</span> 是自然数集合 <span class="tex-math">\mathbb{N}= \{1, 2, \dots\}</span> 上的计数测度，假设 <span class="tex-math">f : \mathbb{N}\times \mathbb{N}\to \mathbb{R}</span> 定义为（10分） <span class="tex-math tex-display">f(x, y) = \begin{cases}
    1, &amp; \text{if } x = y, \\
    -1, &amp; \text{if } x = y + 1, \\
    0, &amp; \text{otherwise}.
  \end{cases}</span> 证明 <span class="tex-math tex-display">\int_{\mathbb{N}} \int_{\mathbb{N}} f(x, y) \,\mathrm{d}\mu(x) \,\mathrm{d}\mu(y) \neq \int_{\mathbb{N}} \int_{\mathbb{N}} f(x, y) \,\mathrm{d}\mu(y) \,\mathrm{d}\mu(x),</span> 说明该结果与 Fubini 定理为何不冲突。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设 <span class="tex-math">f \in \mathrm{AC}[a,b]</span>，证明：<span class="tex-math">f</span> 将零测集映为零测集。（10分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>假设 <span class="tex-math">[0,1] \cap \mathbb{Q}= \{r_1, r_2, \dots\}</span>，记 <span class="tex-math">I_n = \left(r_n - \frac{1}{2^n}, r_n + \frac{1}{2^n}\right)</span>，证明（10分） <span class="tex-math tex-display">\sum_{n=1}^\infty \chi_{I_n}(x) \in L^2[0,1] \setminus \mathcal{R}[0,1].</span> <span class="exam-note">（注：<span class="tex-math">\mathcal{R}[0,1]</span> 通常指 <span class="tex-math">[0,1]</span> 上的 Riemann 可积函数类，这里保持原题符号）</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>假设 <span class="tex-math">f : [0,1] \to [0,1]</span> 是 Cantor 函数：（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断下列是否正确：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">f \in \mathrm{AC}[0,1]</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">f \in \mathrm{BV}[0,1]</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">f \in \mathrm{Lip}[0,1]</span>；</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p><span class="tex-math">f'</span> 几乎处处存在，而且 <span class="tex-math">f' \in L^1[0,1]</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^1 f'(x) \,\mathrm{d}x - f(1) + f(0)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\operatorname*{ess\,sup}_{x \in [0,1]} f(x)</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\operatorname*{ess\,sup}_{x \in [0,1]} f'(x)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 <span class="tex-math">V_0^1 f</span>（即 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上的全变差）。</p>
</dd>
</dl>
</dd>
</dl>
</div>
