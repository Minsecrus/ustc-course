---
title: "2021 年春季学期微分方程 II（H）期末试卷"
---

# 2021 年春季学期微分方程 II（H）期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-final-h/2021-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>在试卷正文中，我们始终假定 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 为有界集且具有 <span class="tex-math">C^\infty</span> 边界 <span class="tex-math">\partial\Omega</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span>[10 分]</span> Assume <span class="tex-math">u \in L^1_{\mathrm{loc}}(\Omega)</span> and <span class="tex-math">V \subset\subset \Omega</span>. For <span class="tex-math">1 &lt; p &lt; \infty</span>, if <span class="tex-math">u \in L^p(V)</span> and the differential quotient of <span class="tex-math">u</span> satisfies <span class="tex-math tex-display">\|D^h u\|_{L^p(V)} \le C</span> for some constant <span class="tex-math">C</span> and for all <span class="tex-math">0 &lt; h &lt; \frac{1}{2}\operatorname{dist}(V, \partial\Omega)</span>, show that <span class="tex-math tex-display">u \in W^{1,p}(V), \qquad \text{with} \quad \|Du\|_{L^p(V)} \le C.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span>[25 分]</span> Assume that <span class="tex-math">a^{ij}(x) \in C^1(\Omega)</span>, <span class="tex-math">a^{ij}(x) = a^{ji}(x)</span> and <span class="tex-math">(a^{ij}(x)) \ge \theta I &gt; 0</span> for all <span class="tex-math">x \in \Omega</span>, <span class="tex-math">f \in L^2(\Omega)</span>. Suppose that <span class="tex-math">u \in H^1(\Omega)</span> is a weak solution of <span class="tex-math tex-display">-\sum_{i,j=1}^{n} \bigl(a^{ij}(x) u_{x_i}\bigr)_{x_j} = f(x) \qquad \text{in } \Omega.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that for each <span class="tex-math">V \subset\subset \Omega</span>, there exists a constant <span class="tex-math">C = C(V, \Omega, a^{ij})</span> such that <span class="tex-math tex-display">\|u\|_{H^1(V)} \le C\left(\|f\|_{L^2(\Omega)} + \|u\|_{L^2(\Omega)}\right).</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Show that for each <span class="tex-math">V \subset\subset \Omega</span>, there exists a constant <span class="tex-math">C = C(V, \Omega, a^{ij})</span> such that <span class="tex-math tex-display">\|u\|_{H^2(V)} \le C\left(\|f\|_{L^2(\Omega)} + \|u\|_{L^2(\Omega)}\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span>[15 分]</span> Assume that <span class="tex-math">b^i(x) \in C^1(\bar{\Omega})</span>. Let <span class="tex-math">u \in C^3(\Omega) \cap C^1(\bar{\Omega})</span> be a solution of <span class="tex-math tex-display">\Delta u(x) = \sum_{i=1}^{n} b^i(x) u_{x_i}(x) \qquad \text{in } \Omega.</span> Show that there exists a constant <span class="tex-math">C = C(\Omega, b^i)</span> such that <span class="tex-math tex-display">\max_{x \in \bar{\Omega}} |Du|(x) \le C\left(\max_{\partial\Omega} |Du| + \max_{\partial\Omega} |u|\right).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span>[20 分]</span> Let <span class="tex-math">0 &lt; T &lt; \infty</span> and <span class="tex-math">\Omega_T = \Omega \times (0, T]</span>, <span class="tex-math">\Gamma_T = \bar{\Omega}_T \setminus \Omega_T</span>. Denote <span class="tex-math tex-display">Lu = -\sum_{i,j=1}^{n} a^{ij}(x,t) u_{x_i x_j}(x,t) + \sum_{i=1}^{n} b^i(x,t) u_{x_i}(x,t) + c(x,t) u(x,t)</span> where <span class="tex-math">a^{ij}, b^i, c \in C(\bar{\Omega}_T)</span>, <span class="tex-math">a^{ij} = a^{ji}</span> and <span class="tex-math">(a^{ij}(x,t)) \ge \theta I &gt; 0</span>. Given <span class="tex-math">f, \varphi \in C(\bar{\Omega}_T)</span> and <span class="tex-math">g \in C(\bar{\Omega})</span>, suppose <span class="tex-math">u \in C^2_1(\Omega_T) \cap C(\bar{\Omega}_T)</span> is a solution to the initial/boundary-value problem <span class="tex-math tex-display">\left\{
    \begin{aligned}
      u_t + Lu &amp;= f &amp;&amp; \text{in } \Omega_T \\
      u &amp;= \varphi &amp;&amp; \text{on } \partial\Omega \times [0, T] \\
      u &amp;= g &amp;&amp; \text{on } \Omega \times \{t = 0\}.
    \end{aligned}
    \right.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Assume that <span class="tex-math">f \ge 0</span> in <span class="tex-math">\Omega_T</span>, <span class="tex-math">\varphi \ge 0</span> on <span class="tex-math">\partial\Omega \times [0, T]</span> and <span class="tex-math">g \ge 0</span> in <span class="tex-math">\Omega</span>. Show that <span class="tex-math">u \ge 0</span> in <span class="tex-math">\Omega_T</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Show that there exists a constant <span class="tex-math">C</span> depending on <span class="tex-math">\Omega, L, T</span> such that <span class="tex-math tex-display">\max_{\bar{\Omega}_T} |u(x,t)| \le C\left(\max_{\partial\Omega \times [0,T]} |\varphi| + \max_{\bar{\Omega}} |g| + \max_{\bar{\Omega}_T} |f|\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span>[20 分]</span> Assume <span class="tex-math">u</span> is a smooth solution of the hyperbolic PDE <span class="tex-math tex-display">u_{tt} - \sum_{i,j=1}^{n} a^{ij}(x) u_{x_i x_j} + c(x) u = 0 \qquad \text{in } \mathbb{R}^n \times (0, \infty),</span> where the coefficients <span class="tex-math">a^{ij}(x)</span> and <span class="tex-math">c(x) \ge 0</span> are smooth and independent of time, <span class="tex-math">a^{ij} = a^{ji}</span> and <span class="tex-math">(a^{ij}(x)) \ge \theta I &gt; 0</span>. Fix a space-time point <span class="tex-math">(x_0, t_0) \in \mathbb{R}^n \times (0, \infty)</span>, and let <span class="tex-math">q(x) = \operatorname{dist}_{a^{ij}}(x, x_0)</span> denote the distance of <span class="tex-math">x</span> to <span class="tex-math">x_0</span> with respect to the Riemannian metric <span class="tex-math">(a^{ij})</span>, which means that <span class="tex-math">q(x)</span> satisfies <span class="tex-math tex-display">q(x_0) = 0, \qquad \sum_{i,j=1}^{n} a^{ij}(x) q_{x_i}(x) q_{x_j}(x) \equiv 1, \quad q &gt; 0 \quad \text{in } \mathbb{R}^n \setminus \{x_0\}.</span> Define the curved backwards wave cone<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">K = \{(x,t) \mid q(x) &lt; t_0 - t,\ 0 \le t &lt; t_0\}.</span> Show that if <span class="tex-math">u \equiv u_t \equiv 0</span> in <span class="tex-math">K_0 = K \cap \{t = 0\}</span>, then <span class="tex-math">u \equiv 0</span> within <span class="tex-math">K</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span>[20 分]</span> Apply the method of <em>Calculus of Variation</em> to prove that for every <span class="tex-math">f \in L^{\frac{2n}{n+2}}(\Omega)</span> and <span class="tex-math">g \in H^1(\Omega)</span> with <span class="tex-math">n &gt; 2</span>, there exists a unique weak solution <span class="tex-math">u \in H^1(\Omega)</span> of <span class="tex-math tex-display">\left\{
    \begin{aligned}
      -\Delta u &amp;= f(x) &amp;&amp; \text{in } \Omega \\
      u &amp;= g &amp;&amp; \text{on } \partial\Omega.
    \end{aligned}
    \right.</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处印刷为 <span class="tex-math">t - t_0</span>，已手写划去并更正为 <span class="tex-math">t_0 - t</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
