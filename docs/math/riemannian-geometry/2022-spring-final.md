---
title: "2022 年春季学期黎曼几何期末试卷"
---

# 2022 年春季学期黎曼几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2022-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>All Riemannian manifolds are assumed to be connected.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(25 marks) Let <span class="tex-math">M^n(k)</span> be an <span class="tex-math">n</span> dimensional simply connected space form with constant sectional curvature <span class="tex-math">k\in\mathbb{R}</span>. Pick a <span class="tex-math">p\in M</span> and a normal geodesic <span class="tex-math">\gamma:[0,+\infty)\to M</span> with <span class="tex-math">\gamma(0)=p</span>. Give the answers to the following questions directly.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Find the cut point of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span> if exists.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Find the first conjugate point of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span> if exists.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Suppose <span class="tex-math">k&gt;0</span>. What is the index of the geodesic <span class="tex-math">\gamma|_{[0,\frac{2\pi}{\sqrt{k}}]}</span>?</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Suppose <span class="tex-math">k&lt;0</span>, <span class="tex-math">n=2</span>. For any <span class="tex-math">0&lt;r&lt;+\infty</span>, what is the length of the curve <span class="tex-math">\{x:d(p,x)=r\}</span>?</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>Suppose <span class="tex-math">k&gt;0</span>. For any <span class="tex-math">0&lt;r&lt;+\infty</span>, what is the volume of the ball <span class="tex-math">B_p(r)</span>?</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10 marks) Consider the upper half-plane <span class="tex-math tex-display">\mathbb{R}_+^2:=\{(x,y)\in\mathbb{R}^2:y&gt;0\}.</span> We assign the following Riemannian metric: <span class="tex-math tex-display">g_{11}=1,\ g_{12}=g_{21}=0,\ g_{22}=\frac1y.</span> Please determine whether this Riemannian manifold is complete or not and explain the reason.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(10 marks) Let <span class="tex-math">(M^n,g)</span> be an <span class="tex-math">n</span> dimensional complete Riemannian manifold with nonnegative Ricci curvature. Let <span class="tex-math">\rho(\cdot):=d(p,\cdot)</span> be the Riemannian distance function to the point <span class="tex-math">p</span>. Show that at any point <span class="tex-math">q\in M\setminus\{p,C_p\}</span>, where <span class="tex-math">C_p</span> is the cut locus of <span class="tex-math">p</span>, we have <span class="tex-math tex-display">(\Delta\rho)'\le-\frac{(\Delta\rho)^2}{n-1},</span> where <span class="tex-math">(\Delta\rho)'(q)=\frac{d}{dt}|_{t=d(p,q)}(\Delta\rho)(\gamma(t))</span> is the derivative along the radial normal geodesic <span class="tex-math">\gamma</span> with <span class="tex-math">\gamma(0)=p</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(23 marks) Let <span class="tex-math">(M^n,g)</span> be an <span class="tex-math">n</span>-dimensional Riemannian manifold. Consider the (0,4)-tensor <span class="tex-math">B</span> defined below: <span class="tex-math tex-display">\begin{align*}
B(X,Y,Z,W):={}&amp;\operatorname{Ric}(X,Z)g(Y,W)+\operatorname{Ric}(Y,W)g(X,Z)\\
&amp;-\operatorname{Ric}(X,W)g(Y,Z)-\operatorname{Ric}(Y,Z)g(X,W)-R(X,Y,Z,W),
\end{align*}</span> for any <span class="tex-math">X,Y,Z,W\in\Gamma(TM)</span>. Here we use <span class="tex-math">\operatorname{Ric}</span> for the Ricci curvature tensor and <span class="tex-math">R</span> for the Riemannian curvature tensor.</p>
<p>We denote by <span class="tex-math">G</span> the following (0,4)-tensor: <span class="tex-math tex-display">G(X,Y,Z,W):=g(X,Z)g(Y,W)-g(X,W)g(Y,Z).</span> For any <span class="tex-math">p\in M</span> and any two linearly independent tangent vectors <span class="tex-math">X,Y\in T_pM</span>, the <em>bi-Ricci curvature</em> of <span class="tex-math">X,Y</span> is defined by <span class="tex-math tex-display">\operatorname{BRic}(X,Y):=\frac{B(X,Y,X,Y)}{G(X,Y,X,Y)}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that the bi-Ricci curvature <span class="tex-math">\operatorname{BRic}(X,Y)</span> only depends on the section <span class="tex-math">\Pi</span> spanned by <span class="tex-math">X</span> and <span class="tex-math">Y</span>, i.e., it is independent of the choices of the basis <span class="tex-math">X,Y</span> in <span class="tex-math">\Pi</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>When <span class="tex-math">n=3</span>, show that <span class="tex-math">\operatorname{BRic}(\Pi_p)=\frac12S(p)</span>, for any <span class="tex-math">p\in M</span> and any section <span class="tex-math">\Pi_p\subset T_pM</span>, where <span class="tex-math">S(p)</span> stands for the scalar curvature at <span class="tex-math">p</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>When <span class="tex-math">n\ge4</span>, suppose that <span class="tex-math">\operatorname{BRic}(\Pi_p)=f(p)</span>, where <span class="tex-math">\Pi_p</span> is an arbitrary section of <span class="tex-math">T_pM</span>, depends only on <span class="tex-math">p</span>. We further assume that <span class="tex-math">(M^n,g)</span> is Einstein. Show that <span class="tex-math">(M^n,g)</span> has constant bi-Ricci curvature.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Show that <span class="tex-math">(M^n,g)</span> has constant bi-Ricci curvature <span class="tex-math">k</span> if and only if <span class="tex-math">B=kG</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(12 marks) Let <span class="tex-math">(M^n,g)</span> be a Riemannian manifold with non-positive sectional curvature.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that, for all <span class="tex-math">p</span>, the set of conjugate points of <span class="tex-math">p</span> along any geodesic starting from <span class="tex-math">p</span> is empty.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">\gamma:[0,\ell]\to M</span> be a normal closed geodesic with <span class="tex-math">\gamma(0)=\gamma(\ell)=p\in M</span> such that the parallel transport map <span class="tex-math tex-display">\mathcal{P}_{\gamma,0,\ell}:T_pM\to T_pM</span> has positive determinant. Assume that <span class="tex-math">n</span> is even. We define the twist <span class="tex-math">\alpha</span> of the closed geodesic <span class="tex-math">\gamma</span> as below: <span class="tex-math tex-display">\alpha:=\min_{V\in T_pM,\,g(V,V)=1,\,g(V,\gamma'(0))=0}\phi(V)</span> where <span class="tex-math">\phi(V)\in[0,\pi]</span> satisfying <span class="tex-math">\cos\phi(V)=g(V,\mathcal{P}_{\gamma,0,\ell}(V))</span>. Show that <span class="tex-math">\alpha=0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">(M^n,g)</span> be a Riemannian manifold. Let <span class="tex-math">\gamma:[0,\ell]\to M</span> be a normal geodesic and <span class="tex-math">U</span> be a non-trivial Jacobi field along <span class="tex-math">\gamma</span>. Construct the following objects and show that your constructions satisfy the required properties.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Find a family of geodesics whose variational field is <span class="tex-math">U</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">(\overline{M}^n,\overline{g})</span> be another Riemannian manifold with the same dimension <span class="tex-math">n</span>, and <span class="tex-math">\overline{\gamma}:[0,\ell]\to\overline{M}</span> be a normal geodesic. Suppose for each <span class="tex-math">t\in[0,\ell]</span>, we have the sectional curvatures <span class="tex-math tex-display">K(\Pi_{\gamma(t)})\le\overline{K}(\overline{\Pi}_{\overline{\gamma}(t)}),</span> holds for any sections <span class="tex-math">\Pi_{\gamma(t)}</span> of <span class="tex-math">T_{\gamma(t)}M</span> and <span class="tex-math">\overline{\Pi}_{\overline{\gamma}(t)}</span> of <span class="tex-math">T_{\overline{\gamma}(t)}\overline{M}</span>. We further assume that <span class="tex-math">\overline{\gamma}</span> has no conjugate points. Find a non-trivial Jacobi field <span class="tex-math">\overline{U}</span> along <span class="tex-math">\overline{\gamma}</span> such that the the index forms satisfy <span class="tex-math tex-display">I(U,U)\ge\overline{I}(\overline{U},\overline{U}).</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
