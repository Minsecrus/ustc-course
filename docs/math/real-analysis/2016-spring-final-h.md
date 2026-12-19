---
title: "2016 年春季学期实分析（H）期末试卷"
---

# 2016 年春季学期实分析（H）期末试卷

<div class="exam-links">

**试题** / [答案](/math/real-analysis/2016-spring-final-h-answers) / [试题+答案](/math/real-analysis/2016-spring-final-h-with-answers) · [下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2016-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2016-spring-final-h/2016-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f:\mathbb{R}\to \mathbb{R}</span> 是绝对连续函数，证明：<span class="tex-math">f</span> 将零测集映成零测集，将（Lebesgue）可测集映成可测集。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">p, q, r \ge 1</span>，<span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">g \in L^q(\mathbb{R}^d)</span>，且 <span class="tex-math">1/p + 1/q = 1/r</span>。证明： <span class="tex-math tex-display">\|fg\|_r \le \|f\|_p \|g\|_q.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>定义卷积如下： <span class="tex-math tex-display">(f * g)(x) = \int_{\mathbb{R}^d} f(x - y) g(y)\,\mathrm{d}y.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 可积，<span class="tex-math">g</span> 有界，证明：<span class="tex-math">f * g</span> 是一致连续的；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 (1) 的条件下，若 <span class="tex-math">g</span> 也可积，证明： <span class="tex-math tex-display">\lim_{|x|\to\infty} (f * g)(x) = 0.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">F \in BV[a, b]</span>，<span class="tex-math">T_F</span> 是其全变差。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\int_a^b |F'(x)|\,\mathrm{d}x \le T_F(a, b)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：上式取等号当且仅当 <span class="tex-math">f</span><span class="exam-errata">（勘误：应为 <span class="tex-math">F</span>）</span> 绝对连续。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设点点连续可微函数 <span class="tex-math">f(x, t) : (0, 1) \times [0, 1] \to \mathbb{R}</span> 满足以下条件：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_{(0,1)\times[0,1]} |\partial_t f|\,\mathrm{d}x\,\mathrm{d}t &lt; \infty;</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\int_{(0,1)} f(x, 0)\,\mathrm{d}x = 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall t \in [0, 1]</span>，<span class="tex-math">\int_{(0,1)} \partial_t f(x, t)\,\mathrm{d}x \le 0</span>。</p>
</dd>
</dl>
<p>请严格证明：<span class="tex-math">\forall t \in (0, 1]</span>，<span class="tex-math">\int_{(0,1]} f(x, t)\,\mathrm{d}x \le 0</span><span class="exam-errata">（勘误：积分域应为 <span class="tex-math">(0,1)</span>）</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f</span> 定义在 <span class="tex-math">[a, b]</span> 上，满足：<span class="tex-math">\forall \epsilon &gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，使得当有限个区间 <span class="tex-math">\{(a_k, b_k)\}_1^n</span>（可以相交）的总长度 <span class="tex-math">\sum_1^n (b_k - a_k) &lt; \delta</span> 时，就有 <span class="tex-math tex-display">\left|\sum_{k=1}^{n} (f(b_k) - f(a_k))\right| &lt; \epsilon.</span> 证明：存在常数 <span class="tex-math">M &gt; 0</span>，使得 <span class="tex-math">\forall x, y \in [a, b]</span>，<span class="tex-math">|f(x) - f(y)| \le M|x - y|</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \Sigma, \mu)</span> 是测度空间，<span class="tex-math">\mu(X) = 1</span>，对任何 <span class="tex-math">X</span> 的子集 <span class="tex-math">E</span>，定义： <span class="tex-math tex-display">\begin{align*}
  \mu^*(E) &amp;= \inf\{\mu(A) \mid A \in \Sigma,\ A \supseteq E\}; \\
  \mu_*(E) &amp;= \sup\{\mu(B) \mid B \in \Sigma,\ B \subseteq E\}
\end{align*}</span> 证明：集合 <span class="tex-math">\{E \subseteq X \mid \mu^*(E) = \mu_*(E)\}</span> 是一个 <span class="tex-math">\sigma</span>-代数。</p>
</dd>
</dl>
</div>
