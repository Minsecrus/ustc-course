---
title: "2017 年春季学期黎曼几何期中试卷"
---

# 2017 年春季学期黎曼几何期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2017-spring-midterm.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2017-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2017-spring-midterm/2017-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2017-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(15 marks) Let <span class="tex-math">(M,g)</span> be a Riemannian manifold.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Let <span class="tex-math">U</span> be a normal neighborhood of <span class="tex-math">p\in M</span> with coordinates <span class="tex-math">(x^1,\dots,x^n)</span>. Consider the radial function on <span class="tex-math">(U\setminus\{p\},x^1,\dots,x^n)</span>: <span class="tex-math tex-display">r=\sqrt{\sum_i (x^i)^2}.</span> Show that <span class="tex-math tex-display">\operatorname{grad}r=\frac{\partial}{\partial r}.</span> (Hint: Use Riemannian polar coordinates.)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>For any <span class="tex-math">X,Y\in\Gamma(TM)</span>, prove that <span class="tex-math tex-display">\operatorname{Hess}f(X,Y)=g(\nabla_X\operatorname{grad}f,Y),</span> where <span class="tex-math">\operatorname{Hess}f:=\nabla^2 f</span> is the Hessian of <span class="tex-math">f</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">(M,g)</span> be compact without boundary, and <span class="tex-math">\varphi_1,\varphi_2</span> are two smooth functions on <span class="tex-math">M</span> such that <span class="tex-math tex-display">\Delta\varphi_i+\lambda_i\varphi_i=0,\ \lambda_i\in\mathbb{R}.</span> Show that if <span class="tex-math">\lambda_1\neq\lambda_2</span>, then <span class="tex-math tex-display">\int_M\varphi_1\varphi_2\mathrm{dvol}=0.</span> (Hint: use Green formula.)</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(15 marks) Let <span class="tex-math">(M,g)</span> be a Riemannian manifold. For any <span class="tex-math">p\in M</span>, the <em>injectivity radius</em> of <span class="tex-math">p</span> is defined as <span class="tex-math tex-display">i(p):=\sup\{\rho&gt;0:\exp_p\text{ is a diffeomorphism on }B(0,\rho)\subset T_pM\}.</span> The injectivity radius of <span class="tex-math">M</span> is then defined as <span class="tex-math tex-display">i(M):=\inf_{p\in M}i(p).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Compute the injectivity radius of the sphere <span class="tex-math">S^2(\frac1k)</span> of radius <span class="tex-math">\frac1k</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that if <span class="tex-math">M</span> is compact, then the injectivity radius <span class="tex-math">i(M)</span> is positive.<br />
(Hint: Use totally normal neighborhood.)</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(25 marks) (Geodesic equation in Finsler geometry)</p>
<p>Finsler geometry is a natural generalization of Riemannian geometry. Let <span class="tex-math">M</span> be an <span class="tex-math">n</span>-dimensional smooth manifold. Let <span class="tex-math">TM:=\bigcup_{x\in M}T_xM</span> be the tangent bundle of <span class="tex-math">M</span>. Each element of <span class="tex-math">TM</span> has the form <span class="tex-math">(x,y)</span>, where <span class="tex-math">x\in M</span> and <span class="tex-math">y\in T_xM</span>. The natural projection <span class="tex-math">\pi:TM\to M</span> is given by <span class="tex-math">\pi(x,y)=x</span>.</p>
<p>A <em>Finsler structure</em> of <span class="tex-math">M</span> is a function <span class="tex-math tex-display">F:TM\to[0,\infty)</span> with the following properties:</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><em>Regularity</em>: <span class="tex-math">F</span> is <span class="tex-math">C^\infty</span> on <span class="tex-math">TM\setminus 0</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><em>Absolute homogeneity</em>: <span class="tex-math">F(x,\lambda y)=|\lambda|F(x,y)</span> for all <span class="tex-math">\lambda\in\mathbb{R}</span>.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><em>Strong convexity</em>: The <span class="tex-math">n\times n</span> Hessian matrix <span class="tex-math tex-display">(g_{ij}):=\left(\left[\frac12F^2\right]_{y^iy^j}\right)</span> is positive-definite at every point of <span class="tex-math">TM\setminus 0</span>. (Explanation of <span class="tex-math">y^i</span>: For any basis <span class="tex-math">\{\frac{\partial}{\partial x^i}\}</span>, express <span class="tex-math">y</span> as <span class="tex-math">y^i\frac{\partial}{\partial x^i}</span>. The Finsler structure <span class="tex-math">F</span> is then a function of <span class="tex-math">(x^1,\dots,x^n,y^1,\dots,y^n)</span>, and <span class="tex-math tex-display">\left[\frac12F^2\right]_{y^iy^j}:=\frac{\partial^2}{\partial y^i\partial y^j}\left[\frac12F^2\right].</span> It can be checked that the positive-definiteness is independent of the choice of <span class="tex-math">\{\frac{\partial}{\partial x^i}\}</span>.)</p>
</dd>
</dl>
<p>Let <span class="tex-math">\gamma:[a,b]\to M</span> be a smooth curve in <span class="tex-math">M</span>. Suppose the parametrization of <span class="tex-math">\gamma</span> is regular, i.e., <span class="tex-math">\dot\gamma(t)\neq0</span>, <span class="tex-math">\forall t\in[a,b]</span>. We can define the length and energy of <span class="tex-math">\gamma</span> to be <span class="tex-math tex-display">\begin{align*}
L(\gamma)&amp;:=\int_a^b F(\gamma(t),\dot\gamma(t))dt,\\
E(\gamma)&amp;:=\frac12\int_a^b F^2(\gamma(t),\dot\gamma(t))dt,
\end{align*}</span> respectively.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove that <span class="tex-math">L(\gamma)</span> does not depend on the choice of a regular parametrization.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that <span class="tex-math">L(\gamma)^2\le 2(b-a)E(\gamma)</span>, and characterize the case when “<span class="tex-math">=</span>” holds.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Suppose that the image <span class="tex-math">\gamma([a,b])</span> falls in a local coordinate <span class="tex-math">(U,x^1,\dots,x^n)</span>. Denote by <span class="tex-math tex-display">\gamma(t):=(x^1(t),\dots,x^n(t)).</span> Show that the Euler-Lagrange equation for <span class="tex-math">E(\gamma)</span> (defined to be the geodesic equation) is <span class="tex-math tex-display">\ddot x^\ell+\frac14 g^{i\ell}\left(\left[F^2\right]_{x^jy^i}y^j-\left[F^2\right]_{x^i}\right)=0,\ \forall\ell=1,\dots,n,</span> where <span class="tex-math">\left(g^{i\ell}\right)</span> is the inverse matrix of <span class="tex-math">(g_{ij})</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(25 marks) Let <span class="tex-math">(M,g)</span> be a Riemannian manifold. Let <span class="tex-math">\nabla^g</span> be the Levi-Civita connection of the metric <span class="tex-math">g</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Derive the following <em>Koszul formula</em> from the definition of Levi-Civita connection: For any <span class="tex-math">X,Y,Z\in\Gamma(TM)</span>, <span class="tex-math tex-display">\begin{align*}
2g(\nabla^g_XY,Z)={}&amp;Xg(Y,Z)+Yg(Z,X)-Zg(X,Y)\\
&amp;-g(X,[Y,Z])+g(Y,[Z,X])+g(Z,[X,Y]).
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Show that for any constant <span class="tex-math">c&gt;0</span>, we have <span class="tex-math">\nabla^{cg}=\nabla^g</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Show that for any constant <span class="tex-math">c&gt;0</span>, the sectional curvature <span class="tex-math">K(cg)</span>, Ricci curvature tensor <span class="tex-math">\operatorname{Ric}(cg)</span>, and scalar curvature <span class="tex-math">S(cg)</span> of <span class="tex-math">(M,cg)</span> satisfy <span class="tex-math tex-display">K(cg)=\frac1cK(g),\quad \operatorname{Ric}(cg)=\operatorname{Ric}(g),\quad S(cg)=\frac1cS(g).</span></p>
</dd>
</dl>
<p>Suppose we have two Riemannian manifolds <span class="tex-math">(M_1,g_1)</span> and <span class="tex-math">(M_2,g_2)</span>. Then the product <span class="tex-math">M_1\times M_2</span> has a natural metric <span class="tex-math">g=g_1+g_2</span>: At each <span class="tex-math">(p,q)\in M_1\times M_2</span>, a vector <span class="tex-math">X_{(p,q)}\in T_{(p,q)}(M_1\times M_2)</span> can be written as <span class="tex-math tex-display">X_{(p,q)}=(X_1,0)_{(p,q)}+(0,X_2)_{(p,q)},</span> where <span class="tex-math">X_i\in\Gamma(TM_i)</span>, <span class="tex-math">i=1,2</span>. Then the metric <span class="tex-math">g=g_1+g_2</span> is given by <span class="tex-math tex-display">g(X,Y):=g_1(X_1,Y_1)+g_2(X_2,Y_2),\ \forall X,Y.</span></p>
<dl class="exam-list">
<dt><span>(4)</span></dt>
<dd>
<p>Show that <span class="tex-math">\nabla^g_{(X_1,0)}(0,Y_2)=0</span> for any <span class="tex-math">X_1\in\Gamma(TM_1)</span>, <span class="tex-math">Y_2\in\Gamma(TM_2)</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>Compute the sectional curvature <span class="tex-math">K((V,0)_{(p,q)},(0,W)_{(p,q)})</span>, where <span class="tex-math">V\in T_pM_1</span>, <span class="tex-math">W\in T_qM_2</span>. Does <span class="tex-math">S^2\times S^2</span> have positive sectional curvature everywhere with the metric <span class="tex-math">g=g_{can}+g_{can}</span>? (Here <span class="tex-math">g_{can}</span> is the canonical metric on <span class="tex-math">S^2</span>.)</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">(M,g)</span> be a complete Riemannian manifold, and let <span class="tex-math">N\subset M</span> be a compact submanifold of <span class="tex-math">M</span> without boundary.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that <span class="tex-math">N</span> with the induced metric from <span class="tex-math">(M,g)</span> is complete.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">p_0\in M</span>, <span class="tex-math">p_0\notin N</span>, and let <span class="tex-math">d(p_0,N):=\inf_{q\in N}d(p_0,q)</span> be the distance from <span class="tex-math">p_0</span> to N. Show that there exists a point <span class="tex-math">q_0\in N</span> such that <span class="tex-math tex-display">d(p_0,q_0)=d(p_0,N).</span> Moreover, a minimizing geodesic <span class="tex-math">\gamma:[a,b]\to M</span> which joins <span class="tex-math">p_0</span> to <span class="tex-math">q_0</span> is orthogonal to <span class="tex-math">N</span> at <span class="tex-math">q_0</span>, that is, <span class="tex-math">g(\dot\gamma(b),V)=0</span>, for any <span class="tex-math">V\in T_{q_0}N\subset T_{q_0}M</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Given <span class="tex-math">p\in M</span>. Suppose <span class="tex-math">exp_p</span> is a diffeomorphism on <span class="tex-math">B(0,r)\subset T_pM</span>. Then we denote by <span class="tex-math">B_r(p):=exp_p(B(0,r))</span> the normal ball with center <span class="tex-math">p</span> and radius <span class="tex-math">r</span>. Consider the particular submanifold <span class="tex-math">N:=exp_p(\partial B(0,r))</span>. For any <span class="tex-math">p_0\notin B_r(p)</span>, prove that there exists <span class="tex-math">q_0\in N</span> such that <span class="tex-math tex-display">d(p,p_0)=r+d(q_0,p_0).</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
