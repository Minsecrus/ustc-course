---
title: "2016 年春季学期黎曼几何期中试卷"
---

# 2016 年春季学期黎曼几何期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2016-spring-midterm.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2016-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2016-spring-midterm/2016-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2016-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>For some of you who feel nervous, here are some randomly chosen formulae:</p>
<p><span>[Warning: It is very possible that most of them are <strong>NOT</strong> needed in this exam.]</span></p>
<p><span> <span class="tex-math tex-display">\begin{gather*}
\frac{dE(\gamma_s)}{ds}(0)=-\int_a^b\langle V(t),\nabla_{\dot\gamma}\dot\gamma\rangle\,dt+\langle V,\dot\gamma\rangle\big|_a^b.\\
\frac{d^2E(\gamma_s)}{ds^2}(0)=-\int_a^b\langle V(t),\nabla_{\dot\gamma}\nabla_{\dot\gamma}V(t)+R(\dot\gamma,V)\dot\gamma(t)\rangle\,dt+\langle V,\nabla_{\dot\gamma}V\rangle\big|_a^b+\langle\nabla_Vf_s,\dot\gamma\rangle\big|_a^b.\\
(\nabla_XT)(\omega_1,\cdot,\omega_r,Y_1,\cdot,Y_s)=X(T(\omega_1,\cdot,\omega_r,Y_1,\cdot,Y_s))-\textstyle\sum_iT(\cdot,\nabla_X\omega_i,\cdots)-\sum_jT(\cdots,\nabla_XY_j,\cdot).\\
2\Gamma_{ij}^l=g^{lk}(\partial_jg_{ki}+\partial_ig_{jk}-\partial_kg_{ij}).\\
R_{ijk}{}^l=-\Gamma_{jk}^s\Gamma_{is}^l+\Gamma_{ik}^s\Gamma_{js}^l-\partial_i\Gamma_{jk}^l+\partial_j\Gamma_{ik}^l\\
(\nabla_XR)(Y,Z,W)+(\nabla_YR)(Z,X,W)+(\nabla_ZR)(X,Y,W)=0.\\
Rm=W+\frac{1}{m-2}E\mathbin{\bigcirc\mkern-15mu\wedge}g+\frac{S}{2m(m-1)}g\mathbin{\bigcirc\mkern-15mu\wedge}g\\
W=Rm-\frac{1}{m-2}\left(\mathrm{Ric}-\frac{S}{2(m-1)}g\right)\mathbin{\bigcirc\mkern-15mu\wedge}g\\
T_1\mathbin{\bigcirc\mkern-15mu\wedge}T_2(X,Y,Z,W)=T_1(X,Z)T_2(Y,W)-T_1(Y,Z)T_2(X,W)-T_1(X,W)T_2(Y,Z)+T_1(Y,W)T_2(X,Z).\\
\ddot x^k(t)+\dot x^i(t)\dot x^j(t)\Gamma_{ij}^k=0,\quad 1\le k\le m.\\
\nabla_{\dot\gamma}\nabla_{\dot\gamma}X+R(\dot\gamma,X)\dot\gamma=0
\end{gather*}</span> </span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) <strong>Write down the definitions of</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><em>Isometry</em> and <em>local isometry</em>:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>An <em>isometry</em> <span class="tex-math">f:(M,g)\to(N,h)</span> is <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>A <em>local isometry</em> <span class="tex-math">f:(M,g)\to(N,h)</span> is <span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><u><strong>Three</strong></u> definitions of the <em>Laplace-Beltrami operator</em> <span class="tex-math">\Delta</span>:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Delta=</span> <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Delta=</span> <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Delta=</span> <span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>The <em>linear connection</em> and the <em>Levi-Civita connection</em></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>A <em>linear connection</em> on <span class="tex-math">M</span> is <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>A <em>Levi-Civita connection</em> on <span class="tex-math">(M,g)</span> is <span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>The <em>conjugate points</em> and <em>cut points</em> of <span class="tex-math">p=\gamma(0)</span> along a geodesic <span class="tex-math">\gamma:[0,+\infty]\to M</span>:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>We say <span class="tex-math">q=\gamma(t_0)</span> is a <em>conjugate point</em> of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span> if <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>We say <span class="tex-math">q=\gamma(t_0)</span> is a <em>cut point</em> of <span class="tex-math">p</span> along <span class="tex-math">\gamma</span> if <span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>The <em>length</em> and <em>energy</em> of a curve <span class="tex-math">\gamma:[a,b]\to M</span>:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">L(\gamma)=</span> <span class="blank"></span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">E(\gamma)=</span> <span class="blank"></span></p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) Which of the following statements are correct? Write a “T” before the correct ones and write an “F” before the wrong ones.</p>
<dl class="exam-list">
<dt><span>()</span></dt>
<dd>
<p>Any two points on a Riemannian manifold can be connected by a geodesic.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>The distance function <span class="tex-math">f(x):=d(p,x)</span> is absolutely continuous.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>If <span class="tex-math">\nabla^1</span> and <span class="tex-math">\nabla^2</span> are linear connections on <span class="tex-math">M</span>, and <span class="tex-math">a,b&gt;0</span>, then <span class="tex-math">a\nabla^1+b\nabla^2</span> is also a linear connection on <span class="tex-math">M</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>If <span class="tex-math">X_1(p)=Y_1(p)</span> and <span class="tex-math">X_2(p)=Y_2(p)</span>, then <span class="tex-math">\left(\nabla_{X_1}Y_1\right)(p)=\left(\nabla_{X_2}Y_2\right)(p)</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>If <span class="tex-math">p=\gamma(a)</span> has no conjugate point along <span class="tex-math">\gamma:[a,b]\to M</span>, then <span class="tex-math">\gamma</span> is a minimizing geodesic connecting <span class="tex-math">p</span> and <span class="tex-math">q=\gamma(b)</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>The Riemann curvature tensor satisfies <span class="tex-math">Rm(U,S,T,C)=Rm(C,T,S,U)</span>.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p>Any pseudo-Riemannian manifold admits a unique linear connection that is torsion free and compatible with the pseudo-Riemannian metric.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p><span class="tex-math">S^2</span> admits no Riemannian metric of non-positive sectional curvature.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p><span class="tex-math">\mathbb{T}^2</span> admits a Riemannian metric of positive Ricci curvature.</p>
</dd>
<dt><span>()</span></dt>
<dd>
<p><span class="tex-math">\mathbb{RP}^2\times\mathbb{RP}^2</span> admits neither a metric of positive sectional curvature, nor a metric of negative sectional curvature.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) Let <span class="tex-math">M</span> be a smooth manifold and let <span class="tex-math">\nabla,\nabla'</span> be two linear connections on <span class="tex-math">M</span>. For any vector fields <span class="tex-math">X,Y\in\Gamma(TM)</span>, define <span class="tex-math tex-display">A(X,Y)=\nabla_XY-\nabla'_XY.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove: <span class="tex-math">A</span> is a 2-tensor.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Suppose <span class="tex-math">g</span> is a Riemannian metric on <span class="tex-math">M</span>, and suppose <span class="tex-math">\nabla</span> is a <span class="tex-math">g</span>-compatible linear connection. Prove: <span class="tex-math">\nabla'</span> is <span class="tex-math">g</span>-compatible if and only if <span class="tex-math tex-display">g(A(X,Y),Z)=-g(Y,A(X,Z)),\qquad\forall X,Y,Z\in\Gamma(TM).</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>As in the Levi-Civita case, a curve <span class="tex-math">\gamma</span> is called a geodesic of <span class="tex-math">\nabla</span> if <span class="tex-math">\nabla_{\dot\gamma}\dot\gamma=0</span>. [The geodesic equations, exponential maps etc can be extended to this setting without any difficulty.] Prove: <span class="tex-math">\nabla</span> and <span class="tex-math">\nabla'</span> have the same geodesics if and only if <span class="tex-math tex-display">A(X,Y)=-A(Y,X),\quad\forall X,Y\in\Gamma(TM).</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) Endow <span class="tex-math">S^2\times S^2</span> with the canonical product metric <span class="tex-math">g=\pi_1^*g_1+\pi_2^*g_2</span>, where <span class="tex-math">g_1=g_2=g_{round}</span>. Prove: It is an Einstein manifold, but it is not locally conformally flat.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) Let <span class="tex-math">M,N</span> be connected Riemannian manifolds of the same dimension and let <span class="tex-math">f_1,f_2:M\to N</span> be local isometries. Moreover, suppose there exists a point <span class="tex-math">p\in M</span> so that <span class="tex-math tex-display">f_1(p)=f_2(p)\quad\text{and}\quad(df_1)_p=(df_2)_p.</span> Prove: <span class="tex-math">f_1=f_2</span>. [Hint: First prove this near <span class="tex-math">p</span>.]</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20<span class="tex-math">'</span>) Let <span class="tex-math">M=\{(x,y)\mid y&gt;0\}</span> be the upper half plane. Define a Riemannian metric on <span class="tex-math">M</span> by <span class="tex-math tex-display">g=y^{2k}(dx\otimes dx+dy\otimes dy),</span> where <span class="tex-math">k\in\mathbb{R}</span> is a constant.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Calculate the Christoffel symbols of <span class="tex-math">(M,g)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Prove: the vertical lines are geodesics, and <span class="tex-math">\frac{\partial}{\partial x}</span> is a Jacobi field along any such geodesics.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Find the (sectional) curvature of <span class="tex-math">(M,g)</span>.<br />
[Hint: You can use the results from (a) <strong>AND</strong> (b).]</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>Find all <span class="tex-math">k</span> so that <span class="tex-math">(M,g)</span> is complete.</p>
</dd>
</dl>
</dd>
</dl>
</div>
