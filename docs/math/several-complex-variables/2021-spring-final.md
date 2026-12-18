---
title: "2021 年春季学期多复变函数论期末试卷"
---

# 2021 年春季学期多复变函数论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（44 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/several-complex-variables/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/raw/2021-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">\mathbb{B}^n</span> be the unit ball in <span class="tex-math">\mathbb{C}^n</span>, <span class="tex-math">U^n := \left\{ (z_1, \dots, z_n) \in \mathbb{C}^n \;\middle|\; \operatorname{Im} z_n &gt; \sum_{j=1}^{n-1} |z_j|^2 \right\}</span>. Prove: <span class="tex-math tex-display">(z_1, \dots, z_n) \longmapsto \left( \frac{z_1}{1+z_n}, \dots, \frac{z_{n-1}}{1+z_n},\, i\frac{1-z_n}{1+z_n} \right)</span> is a biholomorphism from <span class="tex-math">\mathbb{B}^n</span> to <span class="tex-math">U^n</span> and calculate its inverse.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega \subset \mathbb{C}^n</span> be a domain, <span class="tex-math">p &gt; 1</span>, <span class="tex-math">\varphi \in \mathrm{psh}(\Omega)</span>. Define <span class="tex-math tex-display">A^p(\Omega, \varphi) := \left\{ f \in \mathcal{O}(\Omega) \;\middle|\; \int_{\Omega} |f|^p e^{-\varphi}\, d\lambda &lt; +\infty \right\}, \qquad
  \|\cdot\|_{p,\varphi} := \left( \int_{\Omega} |f|^p e^{-\varphi}\, d\lambda \right)^{\frac{1}{p}}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove <span class="tex-math">(A^p(\Omega, \varphi), \|\cdot\|_{p,\varphi})</span> is a complex Banach space.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Calculate <span class="tex-math">\dim_{\mathbb{C}} A^1\bigl({\bcancel{\Omega}},\, \log(1 + |\cdot|^{2021})\bigr)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>For <span class="tex-math">p = (p_1, \dots, p_n) \in (0, +\infty)^n</span>, <span class="tex-math">E_p := \left\{ (z_1, \dots, z_n) \in \mathbb{C}^n \;\middle|\; \sum_{j=1}^{n} |z_j|^{p_j} &lt; n \right\}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove <span class="tex-math">E_p</span> is pseudoconvex.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove <span class="tex-math">E_p</span> is strongly pseudoconvex if and only if <span class="tex-math">p_j = 2</span>, <span class="tex-math">\forall\, 1 \le j \le n</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">\{f_j\}_{j=1}^{\infty} \subset \mathcal{O}(\mathbb{B}^n, E_p)</span> and <span class="tex-math">\{f_j(0)\}_{j=1}^{\infty}</span> converges to <span class="tex-math">(1, \dots, 1)</span>. Show that <span class="tex-math">\{f_j\}_{j=1}^{\infty}</span> converges locally uniformly to <span class="tex-math">(1, \dots, 1)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Prove a domain is pseudoconvex if and only if it is a domain of holomorphy.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">0 \in \Omega \subseteq \mathbb{C}^n</span> be a Reinhardt domain, <span class="tex-math">f \in \mathcal{O}(\Omega)</span>. Prove that <span class="tex-math">f</span> can be written as <span class="tex-math">\sum_{k=0}^{\infty} P_k(z)</span>, where <span class="tex-math">P_k(z) = \sum_{|\alpha|=k} a_\alpha z^\alpha</span> is a (complex) homogeneous polynomial of <span class="tex-math">k</span>-th order, and the series converges normally.</p>
</dd>
</dl>
<p>(Choose one of the following two questions to answer)</p>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\Omega \subset \mathbb{C}^n</span>, <span class="tex-math">\forall v \in C^\infty(\Omega, \mathbb{C})</span>, show that there exist <span class="tex-math">u_1, \dots, u_n \in C^\infty(\Omega, \mathbb{C})</span>, s.t. <span class="tex-math tex-display">\sum_{j=1}^{n} \frac{\partial u}{\partial z_j} = v \quad \text{on } \Omega.</span> （原文如此：分子手写为 <span class="tex-math">\partial u</span>，应指 <span class="tex-math">\partial u_j</span>。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega \subset \mathbb{R}^n</span>, <span class="tex-math">u \in \mathrm{sh}(\Omega)</span>, <span class="tex-math">u \ge 0</span> on <span class="tex-math">\Omega</span>. Prove: <span class="tex-math">u \in W_{\mathrm{loc}}^{1,2}(\Omega)</span> and <span class="tex-math tex-display">\int_{\Omega} |\operatorname{grad} u|^2 \chi^2 \, d\lambda \le 4 \int_{\Omega} u^2 |\operatorname{grad} \chi|^2 \, d\lambda, \qquad \forall \chi \in C_c^1(\Omega, \mathbb{R}).</span></p>
</dd>
</dl>
</div>
