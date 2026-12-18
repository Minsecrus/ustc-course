---
title: "2020 年春季学期黎曼几何期末试卷"
---

# 2020 年春季学期黎曼几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2020-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">S^n</span> be the unit sphere with the canonical round sphere metric. (You can give the answers without explanation.)</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">p\in S^n</span> be a point. What is the cut locus of <span class="tex-math">p</span>?</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">\gamma:[0,\pi+2.5]\to S^n</span> be a normal geodesic. What is the index of <span class="tex-math">\gamma</span>?</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>What is the first non-zero eigenvalue of the Beltrami-Laplace operator on <span class="tex-math">S^n</span>?</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>What is the injectivity radius of <span class="tex-math">S^n</span>?</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(20 marks)</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Consider the differential manifold <span class="tex-math">S^1\times S^2</span>. Decide whether there exists a Riemannian metric on it with <strong>Ricci curvature</strong> everywhere positive. Explain the reason of your judgement.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Consider the differential manifold <span class="tex-math">RP^n\times RP^n</span>. Decide whether there exists a Riemannian metric on it with <strong>sectional curvature</strong> everywhere positive. Explain the reason of your judgement.</p>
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
<p>(15 marks) Let <span class="tex-math">f:M\to M</span> be an isometry of a compact orientable Riemaniann manifold <span class="tex-math">(M,g)</span> with dimension <span class="tex-math">n</span>. Suppose <span class="tex-math">n</span> is odd and <span class="tex-math">f</span> reverses the orientation of <span class="tex-math">M</span>. Assume that there exists <span class="tex-math">p\in M</span> such that <span class="tex-math tex-display">d(p,f(p))=\inf_{q\in M}d(q,f(q)),\ \text{and }d(p,f(p))\neq0.</span> Let <span class="tex-math">\gamma:[0,\ell]\to M</span> be a normal minimizing geodesic from <span class="tex-math">\gamma(0)=p</span> to <span class="tex-math">\gamma(\ell)=f(p)</span>.</p>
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
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(30 marks) Let <span class="tex-math">(M^n,g)</span> be an <span class="tex-math">n</span> dimensional complete Riemannian manifold with <span class="tex-math">\operatorname{Ric}\ge0</span>. Given <span class="tex-math">p\in M</span>, let <span class="tex-math">\gamma:[0,b]\to M</span> be a normal geodesic with no cut point of <span class="tex-math">\gamma(0)=p</span>. Let <span class="tex-math">J_1,J_2,\dots,J_{n-1}</span> be Jacobi fields along <span class="tex-math">\gamma</span> satisfying <span class="tex-math tex-display">\begin{align*}
&amp;J_i(0)=0,\ \ i=1,2,\dots,n-1;\\
&amp;\langle J_i(b),J_j(b)\rangle=\delta_{ij},\ \ i,j=1,2,\dots,n-1;\\
&amp;\langle J_i(b),T(b)\rangle=0,\ \ i=1,2,\dots,n-1,\ \text{where }T(t):=\dot\gamma(t).
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Show that for any <span class="tex-math">i=1,2,\dots,n-1</span> and for any <span class="tex-math">t\in(0,b]</span>, we have <span class="tex-math tex-display">J_i(t)=\left(d\exp_p\right)_{(tT(0))}(t\nabla_TJ_i(0)).</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">\rho(x):=d(x,p)</span>. Show that <span class="tex-math tex-display">\Delta\rho(\gamma(b))=\sum_{i=1}^{n-1}\langle\nabla_TJ_i(b),J_i(b)\rangle.</span> (You can use the variational formulae for length functional without proof.)</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Define <span class="tex-math tex-display">\psi(t):=\frac{|J_1(t)\wedge\cdots\wedge J_{n-1}(t)|}{t^{n-1}\left|\nabla_TJ_1(0)\wedge\cdots\wedge\nabla_TJ_{n-1}(0)\right|},\ \ t\in(0,b].</span> Show that <span class="tex-math tex-display">\frac{d}{dt}_{|t=b}\psi^2(t)\le0.</span> (Hint: Use Laplacian comparison theorem.)</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>Recall that there exists a function <span class="tex-math">\varphi:E(p)\subset T_pM\to\mathbb{R}</span>, such that, <span class="tex-math tex-display">\operatorname{Vol}(B_p(r))=\int_{E(p)\cap B(0,r)}\varphi\,\mathrm{dvol}_{T_pM},\forall r&gt;0,</span> where <span class="tex-math">\mathrm{dvol}_{T_pM}</span> is the Euclidean volume measure on <span class="tex-math">T_pM</span>, <span class="tex-math">B(0,r)</span> is the ball of radius <span class="tex-math">r</span> centered at the origin in <span class="tex-math">T_pM</span>, and <span class="tex-math">B_p(r)</span> is the ball of radius <span class="tex-math">r</span> centered at <span class="tex-math">p</span> in <span class="tex-math">M</span>.</p>
<p>Use (iii) to show that <span class="tex-math tex-display">\operatorname{Vol}(B_p(r))\le\omega_nr^n,</span> where <span class="tex-math">\omega_n</span> is the volume of unit ball in <span class="tex-math">\mathbb{R}^n</span>. (You are NOT allowed to apply Bishop-Gromov Theorem directly.)</p>
</dd>
</dl>
</dd>
</dl>
</div>
