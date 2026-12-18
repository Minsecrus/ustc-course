---
title: "2021 年秋季学期二阶线性椭圆方程期中试卷"
---

# 2021 年秋季学期二阶线性椭圆方程期中试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-elliptic-pde/pdf/2021-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-elliptic-pde/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10) 调和函数有多种定义方式，写出其中 3 种。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10) 判断正误（无需写明理由），设 <span class="tex-math">u</span> 为 <span class="tex-math">(1)</span> 弱解，则</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">a^{ij} \in C^{\alpha}(B_1)</span>，<span class="tex-math">f \in L^q(B_1)</span>，<span class="tex-math">q &gt; n</span>，且 <span class="tex-math">\alpha = 1 - \frac{n}{q}</span>，则 <span class="tex-math">u \in C^{1,\alpha}(B_1)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">a^{ij} \in C^1(B_1)</span>，<span class="tex-math">f \in C(B_1)</span>，则 <span class="tex-math">u \in C^2(B_1)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">a^{ij} \in C^{1,\alpha}(B_1)</span>，<span class="tex-math">f \in C^{\alpha}(B_1)</span>，<span class="tex-math">\alpha \in (0, 1)</span>，则 <span class="tex-math">u \in C^{2,\alpha}(B_1)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(50) 分别用 De Giorgi 迭代与 Moser 迭代证明，若 <span class="tex-math">u</span> 是方程 <span class="tex-math">(1)</span> 的弱解，<span class="tex-math">f \in L^q(B_1)</span>，<span class="tex-math">q &gt; \frac{n}{2}</span>，则对 <span class="tex-math">\forall \theta \in (0, 1)</span>，<span class="tex-math">p &gt; 0</span> 成立， <span class="tex-math tex-display">\begin{gather*}
\sup_{B_\theta} u^+ \le C\left(\frac{1}{(1-\theta)^{\frac{n}{p}}}\|u^+\|_{L^p(B_1)} + \|f\|_{L^q(B_1)}\right), \\
C = C(n, \lambda, \Lambda, p, q).
\end{gather*}</span> （只需写 <span class="tex-math">\theta = \frac{1}{2}</span>，<span class="tex-math">p = 2</span> case，其中一个迭代方法可设 <span class="tex-math">f = 0</span>）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(20) 所有条件同 <span class="tex-math">(3)</span>，证明 <span class="tex-math">\exists \alpha \in (0, 1)</span> s.t. <span class="tex-math">u \in C^{\alpha}(B_1)</span>，<span class="tex-math">\alpha = \alpha(n, q, \lambda, \Lambda)</span>。<br />
（Harnack 不等式可不证明直接使用）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(10) <span class="tex-math">u</span> 为 <span class="tex-math">Lu = 0</span> 在 <span class="tex-math">\mathbb{R}^n</span> 中弱解，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">u</span> 有界 <span class="tex-math">\Rightarrow u</span> 常数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\exists</span> 球 <span class="tex-math">B_r(x_0) \subset \mathbb{R}^n</span> s.t. <span class="tex-math">\displaystyle \sup_{B_r(x_0)} u = \sup_{\mathbb{R}^n} u &lt; +\infty \Rightarrow u</span> 常数。</p>
</dd>
</dl>
</dd>
</dl>
<hr />
<p><strong>注：</strong>方程均为 <span class="tex-math">B_1 \subset \mathbb{R}^3</span>（<span class="tex-math">n \ge 3</span>）<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>中的 <span class="tex-math tex-display">\begin{equation}
Lu = -D_j(a^{ij} D_i u) = f(x)
\end{equation}</span> <span class="tex-math">a^{ij}</span> 满足 <span class="tex-math">(\lambda, \Lambda)</span> 一致椭圆。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>上下界 <span class="tex-math">\Rightarrow</span> 本性上下界；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>迭代 lemma 可直接改用<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处手写为 <span class="tex-math">\mathbb{R}^3</span>，结合上下文应为 <span class="tex-math">\mathbb{R}^n</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件此处手写字形似“改用”，结合语境应为“引用”或“使用”。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
