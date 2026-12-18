---
title: "2026 年春季学期黎曼几何期中试卷"
---

# 2026 年春季学期黎曼几何期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2026-spring-midterm.pdf) · [⬇️ 下载 PDF（42 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2026-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2026-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>Notations:</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">R(X, Y)Z := \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z</span>;</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">R(W, Z, X, Y) := \langle R(X, Y)Z, W \rangle</span>.</p>
</dd>
</dl>
<p>In a local chart <span class="tex-math">(U, x)</span>, we have <span class="tex-math tex-display">R^i{}_{k\ell j} = \partial_\ell \Gamma^i_{jk} - \partial_j \Gamma^i_{\ell k} + \Gamma^p_{jk}\Gamma^i_{\ell p} - \Gamma^p_{\ell k}\Gamma^i_{jp},</span> where we use the notation <span class="tex-math">\partial_\ell \Gamma^i_{jk} := \frac{\partial}{\partial x^\ell} \Gamma^i_{jk}</span>. Moreover, we have <span class="tex-math">R_{ik\ell j} := g_{ip} R^p{}_{k\ell j}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(20 marks)</strong> Let <span class="tex-math">M</span> be a smooth manifold, and let <span class="tex-math">g</span> and <span class="tex-math">\tilde{g}</span> be two Riemannian metrics on <span class="tex-math">M</span> such that <span class="tex-math">\tilde{g} \ge g</span> (i.e., <span class="tex-math">\tilde{g}(v, v) \ge g(v, v)</span> for all tangent vectors <span class="tex-math">v</span>). Answer the following questions and provide reasoning for your answers.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>If <span class="tex-math">(M, g)</span> is complete, must <span class="tex-math">(M, \tilde{g})</span> be complete?</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>If <span class="tex-math">(M, \tilde{g})</span> is complete, must <span class="tex-math">(M, g)</span> be complete?</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15 marks)</strong> Let <span class="tex-math">(M, g)</span> be a Riemannian manifold. Let <span class="tex-math">\gamma : [0, \infty) \to M</span> be a normal geodesic with <span class="tex-math">p = \gamma(0)</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Give the definition of a cut point of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Suppose <span class="tex-math">\gamma : [0, a] \to M</span> is a shortest curve connecting <span class="tex-math">p := \gamma(0)</span> and <span class="tex-math">q := \gamma(a)</span>, and there exists another shortest curve connecting <span class="tex-math">p</span> and <span class="tex-math">q</span>. Show that <span class="tex-math">q</span> is the cut point of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(15 marks)</strong> Let <span class="tex-math">(M, g)</span> be the upper half-plane <span class="tex-math">\{(x, y) \in \mathbb{R}^2 : y &gt; 0\}</span>, assigned with the Riemannian metric <span class="tex-math tex-display">g = \frac{1}{y^2} (dx \otimes dx + dy \otimes dy).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Show that the Laplacian satisfies <span class="tex-math tex-display">\Delta = f(x, y) \left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right),</span> for some smooth function <span class="tex-math">f : M \to \mathbb{R}</span>, and determine the expression of <span class="tex-math">f</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Show that the distance function <span class="tex-math">d</span> satisfies <span class="tex-math tex-display">d((x_0, y_0), (x_0, y_1)) = \log \frac{y_1}{y_0}</span> for any given <span class="tex-math">x_0 \in \mathbb{R}</span> and <span class="tex-math">0 &lt; y_0 \le y_1</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15 marks)</strong> Let <span class="tex-math">(M, g)</span> be a complete Riemannian manifold, and let <span class="tex-math">N \subset M</span> be a compact submanifold of <span class="tex-math">M</span> without boundary. Let <span class="tex-math">p_0 \in M \setminus N</span>, and let <span class="tex-math tex-display">d(p_0, N) := \inf_{q \in N} d(p_0, q)</span> be the distance from <span class="tex-math">p_0</span> to N. Show that</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>there exists a point <span class="tex-math">q_0 \in N</span> such that <span class="tex-math">d(p_0, q_0) = d(p_0, N)</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>A minimizing geodesic <span class="tex-math">\gamma : [a, b] \to M</span> which joins <span class="tex-math">p_0</span> to <span class="tex-math">q_0</span> is orthogonal to <span class="tex-math">N</span> at <span class="tex-math">q_0</span>, that is, <span class="tex-math">g(\dot{\gamma}(b), V) = 0</span>, for any <span class="tex-math">V \in T_{q_0} N \subset T_{q_0} M</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(35 marks)</strong> Let <span class="tex-math">(M, g)</span> be an <span class="tex-math">n</span>-dimensional Riemannian manifold, <span class="tex-math">p \in M</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Use the exponential map <span class="tex-math">\exp_p</span> to define a normal coordinate <span class="tex-math">(x^1, x^2, \dots, x^n)</span> centered at <span class="tex-math">p</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Show that in the above normal coordinate, <span class="tex-math tex-display">g_{ij}(p) = \delta_{ij},\quad \Gamma^k_{ij}(p) = 0,\quad \text{and } \partial_k g_{ij}(p) = 0,</span> for any <span class="tex-math">i, j, k \in \{1, 2, \dots, n\}</span>.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Show that in the above normal coordinate, <span class="tex-math tex-display">\partial_\ell \Gamma^k_{ij}(p) + \partial_i \Gamma^k_{j\ell}(p) + \partial_j \Gamma^k_{\ell i}(p) = 0,</span> for any <span class="tex-math">i, j, k, \ell \in \{1, 2, \dots, n\}</span>.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>Show that in the above normal coordinate, <span class="tex-math tex-display">\partial_j \Gamma^i_{k\ell}(p) = -\frac{1}{3} \left(R^i{}_{k\ell j}(p) + R^i{}_{\ell k j}(p)\right),</span> for any <span class="tex-math">i, j, k, \ell \in \{1, 2, \dots, n\}</span>.</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>Show that in the above normal coordinate, <span class="tex-math tex-display">\partial_\ell \partial_k g_{ij}(p) = -\frac{1}{3} \left(R_{ikj\ell} + R_{i\ell jk}\right),</span> for any <span class="tex-math">i, j, k, \ell \in \{1, 2, \dots, n\}</span>.</p>
</dd>
<dt><span>(vi)</span></dt>
<dd>
<p>Show that in the above normal coordinate, the following Taylor expansion holds <span class="tex-math tex-display">g_{ij}(x) = \delta_{ij} - \frac{1}{3} R_{ikj\ell} x^k x^\ell + O(|x|^3),</span> for any <span class="tex-math">i, j \in \{1, 2, \dots, n\}</span>.</p>
</dd>
<dt><span>(vii)</span></dt>
<dd>
<p>In the above normal coordinate, for a small <span class="tex-math">r &gt; 0</span>, consider the curve <span class="tex-math">C_r : [0, 2\pi] \to M</span> such that <span class="tex-math tex-display">C_r(t) := (x^1(t), x^2(t), \dots, x^n(t)),</span> with <span class="tex-math">x^1(t) = r \cos t</span>, <span class="tex-math">x^2(t) = r \sin t</span>, <span class="tex-math">x^k(t) = 0</span> for <span class="tex-math">k \in \{3, \dots, n\}</span>. Let <span class="tex-math">L_r</span> be the length of the curve <span class="tex-math">C_r</span>. Use (vi) to show that <span class="tex-math tex-display">\lim_{r \to 0} \frac{2\pi r - L_r}{r^3} = \frac{\pi}{3} K(\Pi_p),</span> where <span class="tex-math">\Pi_p</span> is the section of <span class="tex-math">T_p M</span> spanned by <span class="tex-math">\frac{\partial}{\partial x^1}(p)</span> and <span class="tex-math">\frac{\partial}{\partial x^2}(p)</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
