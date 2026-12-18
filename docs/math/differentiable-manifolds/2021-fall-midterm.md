---
title: "2021 年秋季学期微分流形期中试卷（A 卷）"
---

# 2021 年秋季学期微分流形期中试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/pdf/2021-fall-midterm.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differentiable-manifolds/pdf/2021-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/latex/2021-fall-midterm/2021-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differentiable-manifolds/raw/2021-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>Unless otherwise stated, smoothness about this exam:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>All manifolds in this exam are smooth <u>and</u> are of dimensions at least 1.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>All maps in this exam are smooth.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>All vector fields in this exam are smooth.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>All distributions in this exam are smooth.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>All group actions in this exam are smooth.</p>
</dd>
</dl>
</div>

## Problem 1 (4 points each, 20 points in total)

<div class="exam-body" v-pre>
<p>Linearization is one of the major themes in this course. <span>[Write down as much details as you can.]</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Let <span class="tex-math">M</span> be a smooth manifold and <span class="tex-math">p\in M</span>. The tangent space <span class="tex-math">T_pM</span> can be viewed as the linearization of <span class="tex-math">M</span> at <span class="tex-math">p</span>. Write down the definition of <span class="tex-math">T_pM</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">f\colon M\to N</span> be a smooth map. The differential <span class="tex-math">df_p\colon T_pM\to T_{f(p)}N</span> is the linearization of <span class="tex-math">f</span> at <span class="tex-math">p</span>. Write down the definition of <span class="tex-math">df_p\colon T_pM\to T_{f(p)}N</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">G</span> be a Lie group. The Lie algebra <span class="tex-math">\mathfrak{g}</span> of <span class="tex-math">G</span> is the linearization of <span class="tex-math">G</span>. Write down the definition of the Lie algebra <span class="tex-math">\mathfrak{g}</span> of a Lie group <span class="tex-math">G</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Any Lie group homomorphism <span class="tex-math">\phi\colon G\to H</span> can be linearized to a Lie algebra homomorphism <span class="tex-math">d\phi\colon\mathfrak{g}\to\mathfrak{h}</span>. Write down the definition of <span class="tex-math">d\phi\colon\mathfrak{g}\to\mathfrak{h}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>The canonical submersion theorem tells us that locally, any submersion can be “linearized” to a simple linear one. Write down the canonical submersion theorem.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>The local Frobenius theorem tells us that if <span class="tex-math">\mathcal{V}</span> is a <span class="tex-math">k</span>-dimensional involutive distribution, then locally, <span class="tex-math">\mathcal{V}</span> can be “linearized” to a simple linear one. Write down the local Frobenius theorem.</p>
</dd>
</dl>
</div>

## Problem 2 (2 points each, 20 points in total)

<div class="exam-body" v-pre>
<p>Which of the following statements are correct? Put a “T” before correct ones, and an “F” before wrong ones.</p>
<dl class="exam-list">
<dt><span>()</span></dt>
<dd>
<p>Any connected component of a smooth manifold <span class="tex-math">M</span> is an open subset in <span class="tex-math">M</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>Let <span class="tex-math">K</span> be a compact subset in <span class="tex-math">M</span>. Then there exists a smooth function <span class="tex-math">f</span> on <span class="tex-math">M</span> so that <span class="tex-math">K=f^{-1}(0)</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>The complex projective plane <span class="tex-math">\mathbb{CP}^2</span> is non-orientable.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>There exists no submersion from <span class="tex-math">\mathrm{O}(n)</span> to <span class="tex-math">\mathrm{SL}(n)</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>The composition of two constant rank maps is still a constant rank map.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>Any proper injective immersion <span class="tex-math">f\colon M\to N</span> between two smooth manifolds is an embedding.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>For any smooth map <span class="tex-math">f\colon S^2\to\mathbb{R}^4</span> and any <span class="tex-math">\varepsilon&gt;0</span>, there is an immersion <span class="tex-math">f_\varepsilon\colon S^2\to\mathbb{R}^4</span> so that <span class="tex-math">|f-f_\varepsilon|&lt;\varepsilon</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>For any smooth manifolds <span class="tex-math">M,N</span>, the property “<span class="tex-math">f\in C^\infty(M,N)</span> is an immersion” is a stable property.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>There exists no smooth vector field on <span class="tex-math">S^2</span> so that <span class="tex-math">X_p=0</span> for exactly one point.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>If <span class="tex-math">X_1,X_2</span> are linearly independent smooth vector fields on <span class="tex-math">M</span>, then near each <span class="tex-math">p\in M</span>, there is a local chart <span class="tex-math">(\varphi,U,V)</span> so that <span class="tex-math">X_1=\partial_{x_1}</span> and <span class="tex-math">X_2=\partial_{x_2}</span> on <span class="tex-math">U</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>On any smooth manifold, there exists at most one Lie group structure.</p>
</dd>
</dl>
</div>

## Problem 3 (4 points each, 20 points in total)

<div class="exam-body" v-pre>
<p>For each of the following statements, write down an example. <span>(No detail is needed.)</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>A smooth map <span class="tex-math">f\colon\mathbb{R}^2\setminus\{(1,0)\}\to\mathbb{R}^2\setminus\{(0,1)\}</span> that is a local diffeomorphism everywhere but not a diffeomorphism.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>A smooth function <span class="tex-math">f\colon S^2\to\mathbb{R}</span> and a regular point <span class="tex-math">p\in S^2</span> of <span class="tex-math">f</span>, so that <span class="tex-math">f(p)</span> is not a regular value of <span class="tex-math">f</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>A continuous function <span class="tex-math">f\colon\mathbb{R}\to\mathbb{R}</span> so that the graph <span class="tex-math">\Gamma_f</span> of <span class="tex-math">f</span> is a smooth submanifold of <span class="tex-math">\mathbb{R}^2</span>, but <span class="tex-math">f</span> itself is not a smooth function.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>A smooth vector field on <span class="tex-math">\mathbb{R}^2</span> that is not complete.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>A smooth distribution on <span class="tex-math">\mathbb{R}^4</span> that is not integrable.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>A smooth function <span class="tex-math">f\in C^\infty(\mathbb{R})</span> whose critical values form an uncountable set.</p>
</dd>
</dl>
</div>

## Problem 4 (10 points)

<div class="exam-body" v-pre>
<p>Define a map <span class="tex-math">f\colon\mathbb{RP}^1\to\mathbb{RP}^n</span> <span class="tex-math">(n\geq 2)</span> by the formula <span class="tex-math tex-display">f([t:s]) := [t^n : t^{n-1}s : \cdots : ts^{n-1} : s^n].</span> Prove: <span class="tex-math">f</span> is an embedding of <span class="tex-math">\mathbb{RP}^1</span> to <span class="tex-math">\mathbb{RP}^n</span>.</p>
</div>

## Problem 5 (15 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>State the theorem of the existence of partition of unity <span>(Yes, you need to define P.O.U.)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">U\subset\mathbb{R}^n</span> be open. Define a bilinear map <span class="tex-math">R_0\colon\Gamma^\infty(TU)\times\Gamma^\infty(TU)\to\Gamma^\infty(TU)</span> by <span class="tex-math tex-display">R_0(X,Y)=\sum_{i,j}X^i(\partial_iY^j)\partial_j,\qquad \text{if } X=\sum_i X^i\partial_i,\ Y=\sum_j Y^j\partial_j.</span> Prove: for any <span class="tex-math">f\in C^\infty(U)</span> and any <span class="tex-math">X,Y\in\Gamma^\infty(TU)</span>, we have <span class="tex-math tex-display">R_0(fX,Y)=fR_0(X,Y)\quad\text{and}\quad R_0(X,fY)=fR_0(X,Y)+(Xf)Y.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Prove: for any smooth manifold <span class="tex-math">M</span>, there exists <span>(not unique)</span> a bilinear map <span class="tex-math">R\colon\Gamma^\infty(TM)\times\Gamma^\infty(TM)\to\Gamma^\infty(TM)</span> so that for any <span class="tex-math">f\in C^\infty(M)</span> and any <span class="tex-math">X,Y\in\Gamma^\infty(TM)</span>, <span class="tex-math tex-display">R(fX,Y)=fR(X,Y)\quad\text{and}\quad R(X,fY)=fR(X,Y)+(Xf)Y.</span></p>
</dd>
</dl>
</div>

## Problem 6 (10 points)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">M,N</span> be smooth manifolds. Prove: A smooth map <span class="tex-math">f\colon M\to N</span> is a diffeomorphism if and only if it is an invertible immersion.</p>
</div>

## Problem 7 (20 points)

<div class="exam-body" v-pre>
<p>Consider the set <span class="tex-math tex-display">M=\left\{(x_1,x_2,y_1,y_2)\in\mathbb{R}^4 \;:\; (x_1-y_1)^2+(x_2-y_2)^2=2\right\}.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove: <span class="tex-math">M</span> is a smooth submanifold of <span class="tex-math">\mathbb{R}^4</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Consider a constant vector field on <span class="tex-math">\mathbb{R}^4</span>, <span class="tex-math tex-display">X=a_1\frac{\partial}{\partial x_1}+a_2\frac{\partial}{\partial x_2}+b_1\frac{\partial}{\partial y_1}+b_2\frac{\partial}{\partial y_2}.</span> Find out all <span class="tex-math">(a_1,a_2,b_1,b_2)</span> so that <span class="tex-math">X</span> is tangent to <span class="tex-math">M</span> at the point <span class="tex-math">(2,2,1,1)\in M</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Prove: <span class="tex-math">M</span> is diffeomorphic to <span class="tex-math">\mathbb{R}^2\times S^1</span>.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>Does the plane <span class="tex-math">P:=\{(c,c,d,d): c,d\in\mathbb{R}\}</span> intersect <span class="tex-math">M</span> transversally in <span class="tex-math">\mathbb{R}^4</span>? Prove you claim.</p>
</dd>
</dl>
</div>

## Problem 8 (15 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Consider the smooth manifold <span class="tex-math">G=\mathrm{GL}(n,\mathbb{R})\times\mathbb{R}^n</span>. Define a multiplication operation on <span class="tex-math">G</span> via <span class="tex-math tex-display">(X,x)\cdot(Y,y):=(XY,Xy+x).</span> Prove: <span class="tex-math">G</span> is a Lie group with respect to this multiplication. <span>(The affine group of <span class="tex-math">\mathbb{R}^n</span>)</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Consider the vector space <span class="tex-math">\mathfrak{g}=\mathfrak{gl}(n,\mathbb{R})\times\mathbb{R}^n</span>. Define a bracket on <span class="tex-math">\mathfrak{g}</span> via <span class="tex-math tex-display">[(A,a),(B,b)]:=(AB-BA,Ab-Ba).</span> Prove: <span class="tex-math">(\mathfrak{g},[\cdot,\cdot])</span> is a Lie algebra.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Define a map <span class="tex-math">e\colon\mathfrak{g}\to G</span> by <span class="tex-math tex-display">e(A,a):=\left(e^A,\sum_{n=1}^{\infty}\frac{1}{n!}A^{n-1}a\right).</span> For any <span class="tex-math">(A,a)\in\mathfrak{g}</span>, let <span class="tex-math">h(t):=e(tA,ta)</span>. Prove: <span class="tex-math">\{h(t)\mid t\in\mathbb{R}\}</span> is a one-parameter subgroup of <span class="tex-math">G</span>.</p>
</dd>
</dl>
</div>

## Problem 9 (10 points)

<div class="exam-body" v-pre>
<p>In class we defined the exponential map for Lie groups. Now for any smooth manifold <span class="tex-math">M</span> and any <span class="tex-math">p\in M</span>, I want to define a local “exponent map” at <span class="tex-math">p</span>. Here is how I define it:</p>
<blockquote>
<p>Take a coordinate chart <span class="tex-math">(\varphi,U,V)</span> around <span class="tex-math">p</span>. For any <span class="tex-math">X_p\in T_pM</span>, we can write <span class="tex-math">X_p=\sum c_i\partial_i|_p</span>. Define a local smooth vector field <span class="tex-math">X</span> on <span class="tex-math">U</span> by letting <span class="tex-math">X_q=\sum c_i\partial_i|_q</span> for any <span class="tex-math">q\in U</span>. By the fundamental theorem of differential equations, there is an <span class="tex-math">\varepsilon_p&gt;0</span> so that the integral curve of <span class="tex-math">X</span> starting at <span class="tex-math">p</span> exists for <span class="tex-math">|t|&lt;\varepsilon_p</span>. It follows that for any <span class="tex-math">\varepsilon&lt;\varepsilon_p</span>, the integral curve <span class="tex-math">\gamma_\varepsilon</span> of the vector field <span class="tex-math">\varepsilon X</span> starting at <span class="tex-math">p</span> exists for <span class="tex-math">|t|&lt;\varepsilon_p/\varepsilon</span>. I define <span class="tex-math">\exp_p(\varepsilon X_p):=\gamma_\varepsilon(1)</span>. By this way I can define <span class="tex-math">\exp_p</span> for all vectors in <span class="tex-math">T_pM</span> that are small enough.</p>
</blockquote>
<p>Find out the mistake(s).</p>
<p><u>Your answer:</u> [write down the mistake(s) with brief explanation/counterexample]</p>
</div>
