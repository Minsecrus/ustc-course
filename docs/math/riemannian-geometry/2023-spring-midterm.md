---
title: "2023 年春季学期黎曼几何期中试卷"
---

# 2023 年春季学期黎曼几何期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2023-spring-midterm.pdf) · [⬇️ 下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2023-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2023-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(15 marks) Let <span class="tex-math">M</span> be a smooth manifold. Let <span class="tex-math">\nabla</span> be an affine connection on <span class="tex-math">M</span>. We define for any <span class="tex-math">X,Y\in\Gamma(TM)</span> <span class="tex-math tex-display">\overline{\nabla}_XY:=\nabla_XY-\frac12T(X,Y),</span> where <span class="tex-math">T</span> is the torsion tensor of <span class="tex-math">\nabla</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\overline{\nabla}</span> is an affine connection.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\overline{\nabla}</span> is torsion free.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>A parametrized curve <span class="tex-math">\gamma=\gamma(t)</span> on <span class="tex-math">M</span> is called <em>a geodesic with respect to an affine connection</em> <span class="tex-math">\nabla</span> if <span class="tex-math">\nabla_{\dot\gamma(t)}\dot\gamma(t)=0</span> for any <span class="tex-math">t</span>. Prove that <span class="tex-math">\nabla</span> and <span class="tex-math">\overline{\nabla}</span> have the same geodesics.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">c:[0,a]\to M</span> be a piecewise smooth curve in a Riemannian manifold <span class="tex-math">(M,g)</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">F:[0,a]\times(-\epsilon,\epsilon)\to M</span> be a piecewise smooth variation of <span class="tex-math">c</span>. Derive the First Variation Formula of the energy functional.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">V(t)</span> be a piecewise smooth vector filed（原文如此） along the curve <span class="tex-math">c</span>. Show that there exists a piecewise smooth variation <span class="tex-math">F:[0,a]\times(-\epsilon,\epsilon)\to M</span> such that <span class="tex-math">V(t)</span> is the variational field of <span class="tex-math">F</span>; in addition, If <span class="tex-math">V(0)=V(a)=0</span>, it is possible to choose <span class="tex-math">F</span> as a <em>proper</em> variation, i.e., <span class="tex-math">F(0,s)=c(0)</span>, <span class="tex-math">F(a,s)=c(a)</span> for all <span class="tex-math">s\in(-\epsilon,\epsilon)</span>.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Prove that a <strong>piecewise smooth</strong> curve <span class="tex-math">c:[0,a]\to M</span> is a geodesic if and only if, for every proper piecewise smooth variation <span class="tex-math">F</span> of <span class="tex-math">c</span>, we have <span class="tex-math tex-display">E'(0)=0.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 marks) Let (M,g) be a Riemannian manifold. Let <span class="tex-math">\nabla</span> be the Levi-Civita connection of the metric <span class="tex-math">g</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>For <span class="tex-math">X,Y,Z\in\Gamma(TM)</span>, compute <span class="tex-math tex-display">\nabla^2Z(Y,X)-\nabla^2Z(X,Y).</span> Here we use <span class="tex-math">\nabla^2\cdot</span> for the second order covariant differentiation.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Use Ricci Identity to prove the Bochner formula: For any <span class="tex-math">f\in C^\infty(M)</span>, it holds that <span class="tex-math tex-display">\frac12\Delta\lvert\operatorname{grad}f\rvert^2-\langle\operatorname{grad}(\Delta f),\operatorname{grad}f\rangle=\lvert\operatorname{Hess}f\rvert^2+\operatorname{Ric}(\operatorname{grad}f,\operatorname{grad}f).</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">M</span> be the upper half-plane <span class="tex-math">\{(x,y)\in\mathbb{R}^2:y&gt;0\}</span>, with the Riemannian metric <span class="tex-math tex-display">\frac{1}{y^2}(dx\otimes dx+dy\otimes dy).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Find a function <span class="tex-math">t\mapsto y(t)</span>, <span class="tex-math">t\in(0,+\infty)</span> such that the curve <span class="tex-math tex-display">\gamma:(0,+\infty)\to M,\ t\mapsto(x_0,y(t)),\ \text{where }x_0\in\mathbb{R},</span> is a geodesics（原文如此） parametrized by arclength.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">0&lt;a&lt;b&lt;+\infty</span>. Let <span class="tex-math">\gamma</span> be as in (i) and <span class="tex-math">\sigma:[a,b]\to M</span> be a smooth curve connecting <span class="tex-math">\gamma(a)</span> and <span class="tex-math">\gamma(b)</span>. Prove that <span class="tex-math tex-display">\operatorname{Length}(\sigma_{|[a,b]})\ge\operatorname{Length}(\gamma_{|[a,b]}).</span> Characterize the case when the equality holds.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(30 marks) Let <span class="tex-math">(M^n,g)</span> be a compact orientable Riemaniann（原文如此） manifold <span class="tex-math">(M,g)</span> with dimension <span class="tex-math">n</span>, where <span class="tex-math">n</span> is odd. Suppose that there exists an isometry <span class="tex-math">f:M\to M</span> which reverses the orientation of <span class="tex-math">M</span>, and there exists <span class="tex-math">p\in M</span> such that <span class="tex-math tex-display">d(p,f(p))=\inf_{q\in M}d(q,f(q)),\ \text{and }d(p,f(p))\neq0.</span> Let <span class="tex-math">\gamma:[0,\ell]\to M</span> be a normal minimizing geodesic from <span class="tex-math">\gamma(0)=p</span> to <span class="tex-math">\gamma(\ell)=f(p)</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">\overline{\gamma}:[0,2\ell]\to M</span> be a curve given by <span class="tex-math tex-display">\overline{\gamma}(t)=\begin{cases}
\gamma(t), &amp; t\in[0,\ell];\\
f(\gamma(t-\ell)), &amp; t\in[\ell,2\ell].
\end{cases}</span> Show that <span class="tex-math">\overline{\gamma}</span> is a smooth curve.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Show that there exists a nontrivial parallel <strong>normal</strong> vector field <span class="tex-math">V(t)</span>, <span class="tex-math">t\in[0,\ell]</span> along <span class="tex-math">\gamma</span> satisfying <span class="tex-math tex-display">V(\ell)=df_p(V(0)).</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Show that <span class="tex-math">M</span> can not have positive sectional curvature.</p>
</dd>
</dl>
</dd>
</dl>
</div>
