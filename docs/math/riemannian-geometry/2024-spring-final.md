---
title: "2024 年春季学期黎曼几何期末试卷"
---

# 2024 年春季学期黎曼几何期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2024-spring-final.pdf)

</div>

## Problem 1. (3 points each, 30 points in total.)

<div class="exam-body" v-pre>
<p>Here is a classical inequality and its Riemannian geometry proof.</p>
<blockquote>
<p><strong>Theorem 1</strong> (<span class="sans-serif">Wirtinger inequality</span>). .Let <span class="tex-math">f:[0,\pi]\to\mathbb{R}</span> be a <span class="tex-math">C^2</span> smooth function with <span class="tex-math">f(0)=f(\pi)=0</span>. Then <span class="tex-math tex-display">\int_0^\pi (f(t))^2\,\mathrm{d}t\le\int_0^\pi (f'(t))^2\,\mathrm{d}t,</span> and equality holds if and only if <span class="tex-math">f(t)=c\sin t</span> for some constant c.</p>
<p><em>Proof.</em> Let <span class="tex-math">\gamma:[0,\pi]\to S^2</span> be a normal geodesic on the round sphere <span class="tex-math">S^2</span> from the north pole <span class="tex-math">p</span> to the south pole <span class="tex-math">q</span>. Take a unit vector <span class="tex-math">v_0\perp\dot\gamma(0)</span> is <span class="tex-math">T_pS^2</span>, and parallel transport it to get a parallel vector field <span class="tex-math">v(t)</span> along <span class="tex-math">gamma</span>, . Consider the vector field <span class="tex-math">X(t)=f(t)v(t)</span> along <span class="tex-math">\gamma</span>, then <span class="tex-math">I(X,X)=\int_0^\pi((f'(t))^2-(f(t))^2)\,\mathrm{d}t</span>. Since <span class="tex-math">q=\gamma(\pi)</span> is the first conjugate point of <span class="tex-math">p=\gamma(0)</span> along <span class="tex-math">gamma</span>, we have <span class="tex-math">I(X,X)\ge0</span>. . Since <span class="tex-math">v(t)\perp\gamma(t)</span>, X has to be normal and thus <span class="tex-math">X(t)=c(\sin t)v(t)</span>. <span class="tex-math">\square</span></p>
</blockquote>
<p>Answer the following questions:</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(6<span class="tex-math">\times</span> 3’) Write down the definitions of the following concepts that appeared above:</p>
<p><u>geodesic</u>: A smooth curve <span class="tex-math">\gamma:[a,b]\to M</span> is called a geodesic if:</p>
<p><u>parallel</u>: A smooth vector field <span class="tex-math">X</span> along <span class="tex-math">\gamma</span> is called parallel if:</p>
<p><u>Jacobi field</u>: A smooth vector field <span class="tex-math">V</span> along <span class="tex-math">\gamma</span> is called a Jacobi field if:</p>
<p><u>conjucate point</u>: We say <span class="tex-math">q=\gamma(t_2)</span> is conjucate to <span class="tex-math">p=\gamma(t_1)</span> along <span class="tex-math">\gamma</span> if:</p>
<p><u>normal</u>: A geodesic <span class="tex-math">\gamma</span> is called a normal geodesic if:</p>
<p><u>normal</u>: A Jacobi field <span class="tex-math">V</span> is called a normal Jacobi field if:</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(3’) In the proof there is a sentence ”… then <span class="tex-math">v(t)\perp\dot\gamma(t)</span> for all <span class="tex-math">t</span>”.Why?</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(3’) Prove <span class="tex-math">I(X,X)=\int_0^\pi((f'(t))^2-(f(t))^2)\,\mathrm{d}t</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(3’) In the last step we used the following result:</p>
<blockquote>
<p>if <span class="tex-math">X(t)=f(t)v(t)</span> is a normal Jacobi field along a geodesic <span class="tex-math">\gamma:[0,t]\to S^2</span>, where <span class="tex-math">v</span> is parallel along <span class="tex-math">\gamma</span>, then there exists constant <span class="tex-math">c</span> and <span class="tex-math">d</span> such that <span class="tex-math tex-display">f(t)=\underline{\hspace{5cm}}.</span></p>
</blockquote>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(3’) In the proof we write ”For the equality to hold, <span class="tex-math">X</span> must be a Jacobi field”. Why?</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(3’) According to Wirtinger inequality, what can you say about the first Dirichlet eigenvalue <span class="tex-math">\lambda_1</span> of the 1-dimensional Riemannian manifold <span class="tex-math">M=[0,\pi]</span>?</p>
</dd>
</dl>
</div>

## Problem 2. (2 points each, 20 points in total.)

<div class="exam-body" v-pre>
<p>Which of the following statements are correct? Write a ”T” before each correct statement, and write an ”F” before each wrong statement.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>() Any smooth manifold <span class="tex-math">M</span> admits a linear connection.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() A linear connection <span class="tex-math">\nabla</span> on a smooth manifold <span class="tex-math">M</span> is flat if and only if near any point there is a local flat frame.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() A Riemannian manifold <span class="tex-math">(M,g)</span> has positive sectional curvature if and only if it has positive curvature operator.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() A compact Riemannian manifold <span class="tex-math">(M,g)</span> has constant sectional curvature 1 if and only if it is isometric to the round sphere <span class="tex-math">S^m</span> or its quotient <span class="tex-math">\mathbb{RP}^m</span> (with induced metric).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() In Riemannian normal coordinates neighborhood <span class="tex-math">U</span>, one has <span class="tex-math">(\nabla_{\partial_i}\partial_j(x))=0</span> for any <span class="tex-math">x\in U</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() On any Riemannian manifold, if <span class="tex-math">d(p,q)=l</span>, then there is a geodesicof length <span class="tex-math">l</span> connecting <span class="tex-math">p</span> and <span class="tex-math">q</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() A smooth curve <span class="tex-math">\gamma</span> connecting <span class="tex-math">p</span> and <span class="tex-math">q</span> minimize the energy functional <span class="tex-math">E</span> in <span class="tex-math">\mathcal{C}_{pq}</span> if and only if it minimize the length functional <span class="tex-math">L</span> in <span class="tex-math">\mathcal{C}_{pq}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() If <span class="tex-math">(M,g)</span> is a complete Riemannian manifold with sectional curvature <span class="tex-math">K\le0</span>, then any <span class="tex-math">p\in M</span> has no conjucate point along any geodesic.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() If <span class="tex-math">p</span> is a cut point of <span class="tex-math">q</span>, then <span class="tex-math">q</span> is a cut point of <span class="tex-math">p</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() Suppose <span class="tex-math">M</span> is compact. If <span class="tex-math">M</span> admits a Riemannian metric with <span class="tex-math">K&lt;0</span>, then <span class="tex-math">M</span> cannot admit a Riemannian metric with <span class="tex-math">Ric\ge0</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>() <span class="tex-math">S^2\times S^2</span> admits a metric with <span class="tex-math">K\ge\frac14</span> and <span class="tex-math">\operatorname{diam}&gt;\pi</span>.</p>
</dd>
</dl>
</div>

## Problem 3. (3 points each, 15 points in total.)

<div class="exam-body" v-pre>
<p>For each of the following, write down an example.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A Riemannian manifold that is not complete, but any two points can be connected by a minimizing geodesic.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A smooth manifold that admits no constant sectional curvature metric.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>A simply-connected non-compact manifold that admits no metric of <span class="tex-math">K&lt;0</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A 4-dimensional compact manifold that admits a metric of <span class="tex-math">Ric&gt;0</span> but admits no metric of <span class="tex-math">K&gt;0</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A 5302-dimensional compact manifold that admits no metric of <span class="tex-math">K&lt;0</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>A compact connected smooth manifold of dimension 2024 that admits no Riemannian metric with <span class="tex-math">Ric&gt;0</span>.</p>
</dd>
</dl>
</div>

## Problem 4. (15 Points.)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">(M,g)</span> be a Riemannian manifold and <span class="tex-math">\nabla</span> the Levi-Civita connection. For any <span class="tex-math">\omega\in\Omega^1(M)</span>, we let <span class="tex-math">X=\sharp\omega</span> be the vector field obtained via musical isomorphism.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>For any <span class="tex-math">Y\in\Gamma^\infty(TM)</span>, express <span class="tex-math">\omega(Y)</span> in terms of <span class="tex-math">X,Y</span> (and the metric <span class="tex-math">g</span>).</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Recall that <span class="tex-math">\nabla X</span> can be viewed as <span class="tex-math">(0,2)</span>-tensor <span class="tex-math tex-display">\nabla X:\Gamma^\infty(TM)\times\Gamma^\infty(TM),\ \nabla X(Y,Z)\colon=\langle\nabla_YX,Z\rangle.</span> Show that <span class="tex-math">\nabla X</span> is symmetric if and only if <span class="tex-math">\mathrm{d}\omega=0</span>.</p>
<p><span>[You may need the formula <span class="tex-math">\mathrm{d}\omega(Y,Z)=Y(\omega(Z))-Z(\omega(Y))-\omega([Y,Z])</span>.]</span></p>
</dd>
</dl>
</div>

## Problem 5. (15 Points.)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">\gamma\colon\mathbb{R}\to M</span> be a smooth curve in <span class="tex-math">(M,g)</span> parametrized by arc length. Suppose there exists an isometry <span class="tex-math">\phi\colon(M,g)\to(M,g)</span> so that <span class="tex-math tex-display">\{p\mid\phi(p)=p\}=\mathrm{Im}(\gamma).</span> Prove: <span class="tex-math">\gamma</span> is a normal geodesic in <span class="tex-math">M</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Give a geodesic <span class="tex-math">\gamma\colon\mathbb{R}\to M</span> on some complete Riemannian manifold for which there is no isometry <span class="tex-math">\phi</span> such that <span class="tex-math">\{p\mid\phi(p)=p\}=\mathrm{Im}(\gamma)</span>.</p>
</dd>
</dl>
</div>

## Problem 6. (25 Points.)

<div class="exam-body" v-pre>
<p>Consider the paraboloid <span class="tex-math tex-display">M=\{(x,y,z)\mid z=x^2+y^2\}\subset\mathbb{R}^3,</span> endowed with the induced Riemannian metric <span class="tex-math">g</span>. Let <span class="tex-math">p=(0,0,0)</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Write down the Riemannian metric tensor <span class="tex-math">g</span> in terms of coordinates <span class="tex-math">x,y</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>find the distance getween <span class="tex-math">p</span> and <span class="tex-math">q=(x_9,y_0,x_0^2+y_0^2)</span>.</p>
<p><span>[You may need <span class="tex-math">\int\sqrt{1+4x^2}=\frac14\ln(|\sqrt{4x^2+1}+2x|)+\frac12x\sqrt{1+4x^2}+C</span>.]</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Find all Christoffel symbols.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Find the sectional curvature <span class="tex-math">K</span> at any point.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Answer the following problems with brief explanation.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">\gamma\colon[0,+\infty)\to M</span> be the curve that is the intersection of <span class="tex-math">M</span> with ” a half with boundary <span class="tex-math">x=y=0</span>”,normalized by arc length, is <span class="tex-math">\gamma</span> a geodesic?</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Are those curves in (a) rays?</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Does <span class="tex-math">p</span> has any conjugate point?</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>Is there any line in <span class="tex-math">(M,g)</span>?</p>
</dd>
</dl>
</dd>
</dl>
</div>

## Problem 7. (10 Points.)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">(M,g)</span> be a complete Riemannian manifold with <span class="tex-math">K\ge0</span>. Suppose <span class="tex-math">\gamma_1,\gamma_2\colon[0,+\infty)\to M</span> be two normal geodesics with <span class="tex-math">\gamma_1(0)=\gamma_2(0)=p</span> and suppose <span class="tex-math">\gamma_1</span> is a ray. Moreover, assume the angle <span class="tex-math">\alpha</span> between <span class="tex-math">\dot\gamma_1(0)</span> and <span class="tex-math">\dot\gamma_2(0)</span> is less than <span class="tex-math">\frac{\pi}{2}</span>. Prove: <span class="tex-math tex-display">d(p,\gamma_2(t))\ge t\cos(\alpha).</span></p>
</div>

## Problem 8. (15 Points.)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">(V,\langle\cdot,\cdot\rangle)</span> be an inner product space of dimension <span class="tex-math">m</span>. Let <span class="tex-math">R\colon V\times V\to\mathbb{R}</span> be a symmetric bilinear form, and <span class="tex-math">S^{m-1}=\{v\in V\mid ||v|=1\}</span> be the unit sphere in <span class="tex-math">V</span>,with area element <span class="tex-math">\mathrm{d}A</span> and area <span class="tex-math">\omega_{m-1}\colon=\int_{S^{m-1}}\mathrm{d}A</span>. Prove <span class="tex-math tex-display">\frac{1}{\omega_{m-1}}\int_{S^{m-1}}R(v,v)\,\mathrm{d}A=\frac1m\mathrm{Tr}(R).</span> [This problem is harder than others.]</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Write down two consequences in Riemannian geometry.</p>
</dd>
</dl>
</div>
