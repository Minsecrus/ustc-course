---
title: "2023 年春季学期黎曼几何期末试卷及参考解答"
---

# 2023 年春季学期黎曼几何期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/riemannian-geometry/2023-spring-final) / [答案](/math/riemannian-geometry/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/riemannian-geometry/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/riemannian-geometry/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>All Riemannian manifolds are assumed to be connected.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(15 marks) Let <span class="tex-math">M_k</span> be a complete simply-connected Riemannian manifold with constant sectional curvature <span class="tex-math">k&gt;0</span>. Let <span class="tex-math tex-display">\gamma:\left[0,\frac{2\pi}{\sqrt{k}}\right]\to M</span> be a normal geodesic. Answer the following questions directly without proofs.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Which point is the cut point of <span class="tex-math">\gamma(0)</span> along <span class="tex-math">\gamma</span>?</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>What is the index of <span class="tex-math">\gamma</span>?</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>What is the injectivity radius of <span class="tex-math">M_k</span>?</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span><em>（以下参考解答为 Junhan Tian 手写的 Reference Answer for RG Final Exam (2023)。）</em></span></p>
<p>(i) <span class="tex-math">\gamma\left(\dfrac{\pi}{\sqrt{k}}\right)</span> (ii) <span class="tex-math">\dim M_k-1</span> (iii) <span class="tex-math">\dfrac{\pi}{\sqrt{k}}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(15 marks) Let <span class="tex-math">(M,g)</span> be a Riemannian manifold with nonnegative Ricci curvature and <span class="tex-math">f:M\to\mathbb{R}</span> be a harmonic function. Suppose that the gradient vector field <span class="tex-math">\operatorname{grad}f</span> has constant norm. Show that <span class="tex-math">\operatorname{grad}f</span> is parallel.</p>
<p><strong>【解答】</strong> By Bochner formula: <span class="tex-math tex-display">\frac12\Delta|\nabla f|^2=|\nabla^2f|^2+\langle\nabla\Delta f,\nabla f\rangle+\operatorname{Ric}(\nabla f).</span> Given <span class="tex-math">\operatorname{Ric}\ge0</span>, <span class="tex-math">\Delta f=0</span> and <span class="tex-math">|\nabla f|\equiv\text{Constant}</span>, we know <span class="tex-math tex-display">0=|\nabla^2f|^2+\operatorname{Ric}(\nabla f)\ge|\nabla^2f|^2\implies\nabla^2f=0,</span> that is: “<span class="tex-math">\nabla f</span> is parallel”.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 marks) Suppose that <span class="tex-math">(\widetilde{M},\widetilde{g})</span> and <span class="tex-math">(M,g)</span> are two Riemannian manifolds and <span class="tex-math">\pi:\widetilde{M}\to M</span> is a Riemannian covering map. Show that <span class="tex-math">(M,g)</span> is complete if and only if <span class="tex-math">(\widetilde{M},\widetilde{g})</span> is complete.</p>
<p><strong>【解答】</strong> By Hopf–Rinow: <span class="tex-math">(M,g)</span> complete <span class="tex-math">\iff\forall\,p\in M,\ v\in T_pM</span>, <span class="tex-math">\exp_p(tv)</span> is well-defined on <span class="tex-math">[0,+\infty)</span>.</p>
<p>Let <span class="tex-math">\pi:\widetilde{M}\to M</span> be the covering map. We know <span class="tex-math">\pi</span> is a local isometry, which means that <span class="tex-math">\pi</span> preserves geodesics. Thus “<span class="tex-math">\gamma:[0,+\infty)\to M</span>” <span class="tex-math">\iff</span> “<span class="tex-math">\tilde\gamma:[0,+\infty)\to\widetilde{M}</span>”.</p>
<p>So <span class="tex-math">(M,g)</span> is complete <span class="tex-math">\iff(\widetilde{M},\widetilde{g})</span> is complete. (Detail elision)</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(20 marks) Let <span class="tex-math">(M,g)</span> be a complete Riemannian manifold, and let <span class="tex-math">N\subset M</span> be a compact submanifold of <span class="tex-math">M</span> without boundary. Let <span class="tex-math">p_0\in M\setminus N</span>, and let <span class="tex-math tex-display">d(p_0,N):=\inf_{q\in N}d(p_0,q)</span> be the distance from <span class="tex-math">p_0</span> to N. Show that there exists a point <span class="tex-math">q_0\in N</span> such that <span class="tex-math tex-display">d(p_0,q_0)=d(p_0,N).</span> Moreover, a minimizing geodesic <span class="tex-math">\gamma:[a,b]\to M</span> which joins <span class="tex-math">p_0</span> to <span class="tex-math">q_0</span> is orthogonal to <span class="tex-math">N</span> at <span class="tex-math">q_0</span>, that is, <span class="tex-math">g(\dot\gamma(b),V)=0</span>, for any <span class="tex-math">V\in T_{q_0}N\subset T_{q_0}M</span>.</p>
<p><strong>【解答】</strong> Choose a sequence <span class="tex-math">\{q_i\}</span>, <span class="tex-math">q_i\in N</span>, s.t. <span class="tex-math">\lim_{i\to\infty}d(q_i,p_0)=d(p_0,N)</span>.</p>
<p>By compactness of <span class="tex-math">N</span>, <span class="tex-math">\exists\,q_0\in N</span> s.t. <span class="tex-math">d(q_0,q_i)\to0</span> as <span class="tex-math">i\to+\infty</span>.</p>
<p>By continuity of the distance function, <span class="tex-math">d(q_i,p_0)\to d(q_0,p_0)</span> as <span class="tex-math">i\to+\infty</span>, thus <span class="tex-math">d(q_0,p_0)=d(p_0,N)</span>.</p>
<p>Moreover, if <span class="tex-math">\exists\,V\in T_{q_0}N</span> s.t. <span class="tex-math">g(\dot\gamma(b),V)&lt;0</span>, consider the following ODE: <span class="tex-math tex-display">\begin{cases}
\nabla_T\nabla_TU+R(U,T)T=0,\\
U(a)=0,\quad U(b)=V,
\end{cases}</span> the unique solution “<span class="tex-math">U</span>” is a Jacobi vector field.</p>
<p>Let <span class="tex-math">\gamma_s(t)=\exp_{p_0}\bigl((t-a)(\dot\gamma(a)+sV)\bigr)</span>. By the First Variation of Length, <span class="tex-math tex-display">\begin{align*}
\left.\frac{d}{ds}L(\gamma_s)\right|_{s=0}&amp;=-\int_a^b\langle V(t),\nabla_{\dot\gamma}\dot\gamma\rangle\,dt+\langle V(b),\dot\gamma(b)\rangle-\langle V(a),\dot\gamma(a)\rangle\\
&amp;=\langle V(b),\dot\gamma(b)\rangle&lt;0.
\end{align*}</span> That means <span class="tex-math">\exists\,s&gt;0</span> s.t. <span class="tex-math">L(\gamma_s)&lt;L(\gamma_0)</span>, then <span class="tex-math">d(p_0,N)\le L(\gamma_s)&lt;L(\gamma_0)=d(p_0,N)</span>. Contradiction!</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(25 marks) Let <span class="tex-math">(M,g)</span> be a Riemannian manifold, and <span class="tex-math">\gamma:[0,\ell]\to M</span> be a normal geodesic. We say that a vector filed（原文如此） <span class="tex-math">U(t)</span> along <span class="tex-math">\gamma</span> is <strong>almost parallel</strong> if there exists a parallel vector field <span class="tex-math">V(t)</span> along <span class="tex-math">\gamma</span> such that <span class="tex-math tex-display">U(t)=f(t)V(t),\quad\text{for some }f\in C^\infty(M).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that if <span class="tex-math">M</span> has constant sectional curvature <span class="tex-math">k</span>, then any normal Jacobi field <span class="tex-math">U(t)</span> along <span class="tex-math">\gamma</span> with <span class="tex-math">U(0)=0</span> is almost parallel.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">(M,g)</span> be a complete simply-connected Riemannian manifold with constant sectional curvature <span class="tex-math">-1</span>. Calculate the volume of the geodesic ball with radius <span class="tex-math">R</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">(E_1(t)=\dot\gamma(t),E_2,\dots,E_n)</span> be a parallel orthonormal frame along <span class="tex-math">\gamma</span>. Then <span class="tex-math">U(t)=f^iE_i(t)</span>; the Jacobi equation tells us: <span class="tex-math tex-display">\nabla_{E_1}\nabla_{E_1}U+R(U,E_1)E_1=0,</span> that is, <span class="tex-math">\ddot f^i+kf^i=0</span> and <span class="tex-math">f^i(0)=0</span>, the solution is: <span class="tex-math tex-display">f^i(t)=\begin{cases}
c^i\cdot\sin\sqrt{k}\,t, &amp; k&gt;0,\\
c^i\cdot t, &amp; k=0,\\
c^i\cdot\sinh\sqrt{-k}\,t, &amp; k&lt;0,
\end{cases}
\qquad(\text{assume }c^2\ne0).</span> Then: <span class="tex-math tex-display">\frac{1}{f^2(t)}\cdot U(t)=\frac{1}{c^2}\bigl(c^i\cdot E_i(t)\bigr),\qquad\nabla\left(\frac{1}{f^2(t)}\cdot U(t)\right)=\frac{c^i}{c^2}\nabla E_i(t)=0.</span> <span class="tex-math">U(t)</span> is almost parallel.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>In polar coordinates <span class="tex-math">(s,\theta_1,\dots,\theta_{n-1})</span>, we know <span class="tex-math tex-display">dV=dy_1\cdots dy_n=s\cdot ds\,d\theta_1\cdots d\theta_{n-1}
\qquad\text{(Remark: 第一次答案中少乘了一个 $s$)},</span> where <span class="tex-math">(y_1,\dots,y_n)</span> is the standard metric with <span class="tex-math">g_{ij}=\dfrac{4}{\left(1-\left(\sum y_i^2\right)\right)^2}\cdot\delta_{ij}</span>.</p>
<p>The normal geodesic is given by <span class="tex-math">r(s)=\dfrac{e^s-1}{e^s+1}</span>, <span class="tex-math">r:[0,+\infty)\to H^n\simeq B_n</span>.</p>
<p>Then <span class="tex-math tex-display">\begin{align*}
\operatorname{Vol}(S^{n-1})&amp;=\operatorname{Vol}_0(S^{n-1})\cdot\sqrt{\det\left(g_{ij}\cdot\frac1r\right)}=\frac{2\pi^{n/2}}{\Gamma\left(\frac n2\right)}\cdot\left(\frac{2}{1-|r|^2}\cdot\frac1r\right)^{n-1}\\
&amp;=\frac{2\pi^{n/2}}{\Gamma\left(\frac n2\right)}\cdot\sinh(s)^{n-1}.
\end{align*}</span> Then <span class="tex-math tex-display">\begin{align*}
B(0,R)&amp;=\int_0^R\frac{2\cdot\pi^{n/2}}{\Gamma\left(\frac n2\right)}\cdot\sinh(s)^{n-1}\,ds\\
&amp;=\frac{2\cdot\pi^{n/2}}{n\cdot\Gamma\left(\frac n2\right)}\cdot\cosh(R)\cdot\operatorname{sech}(R)\cdot\sinh(R)^n\cdot F_1\left(\frac12,\frac n2,\frac{n+2}{2},-\sinh(R)^2\right),
\end{align*}</span> where <span class="tex-math">F_1</span> is the hypergeometric function.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(30 marks) Let <span class="tex-math">(M,g)</span> be a complete noncompact Riemannian manifold with non-negative sectional curvature.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>For any given <span class="tex-math">q\in M</span>, show that there exists a ray emanating from <span class="tex-math">q</span>, i.e. a normal geodesic <span class="tex-math">\gamma:[0,\infty)\to M</span> with <span class="tex-math">\gamma(0)=q</span> and <span class="tex-math">d(q,\gamma(t))=t</span> for any <span class="tex-math">t\ge0</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">b^\gamma:M\to\mathbb{R}</span> be the Busemann function with respect to the ray <span class="tex-math">\gamma</span>. Let <span class="tex-math">p\in M</span> be any given point and <span class="tex-math">\xi:(-a,a)\to M</span> be a given normal geodesic with <span class="tex-math">\xi(0)=p</span>. For any <span class="tex-math">\epsilon&gt;0</span>, show that there exists a lower barrier <span class="tex-math">g_\epsilon</span> for <span class="tex-math">b^\gamma</span> at <span class="tex-math">p</span> such that <span class="tex-math tex-display">\frac{d^2}{dt^2}_{|t=0}g_\epsilon(\xi(t))\ge-\epsilon.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>By noncompactness of <span class="tex-math">M</span>, we can find <span class="tex-math">\{p_i\}</span> s.t. <span class="tex-math">d(p_i,q)\to+\infty</span>. Let <span class="tex-math">\gamma_i</span> be the shortest curve from <span class="tex-math">q</span> to <span class="tex-math">p_i</span>. Then <span class="tex-math">\{\dot\gamma_i(0)\}</span> has a subsequence converging in <span class="tex-math">T_qM</span> to <span class="tex-math">v\in T_qM</span>. Let <span class="tex-math">\gamma(t)=\exp_q(tv)</span>; the subsequence converges on every bounded set <span class="tex-math">\gamma([0,T])</span>, which means <span class="tex-math">d(\gamma(0),\gamma(T))=T</span> for each <span class="tex-math">T\ge0</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Claim: <span class="tex-math">b^\gamma(x)=\lim_{t\to+\infty}\bigl(t-d(x,\gamma(t))\bigr)</span> is convex, i.e. <span class="tex-math tex-display">\lambda_1b^\gamma(\xi(t_1))+\lambda_2b^\gamma(\xi(t_2))\ge b^\gamma\bigl(\xi(\lambda_1t_1+\lambda_2t_2)\bigr).</span> We will prove this claim later.</p>
<p>By convexity, there exists a line below <span class="tex-math">b^\gamma(x)</span> at <span class="tex-math">\xi((-a,a))</span>: that is, <span class="tex-math tex-display">b^\gamma(p)+kt\le b^\gamma(\xi(t)).</span> Let <span class="tex-math">g_\epsilon(\xi(t))=-\epsilon t^2+b^\gamma(p)+kt</span>, then <span class="tex-math">\dfrac{d}{dt}\,g_\epsilon(\xi(t))=-\epsilon\ge-\epsilon</span>.</p>
<p>We prove the claim by the following Toponogov comparison theorem.</p>
<p>Let <span class="tex-math">(M,g)</span> be a Riemannian manifold with <span class="tex-math">\sec\ge0</span>. Then for any three points <span class="tex-math">A_1,A_2,A_3</span> with <span class="tex-math">d(A_i,A_{i+1})=L_{i+2}</span> (index <span class="tex-math">\operatorname{mod}3</span>), let <span class="tex-math">p</span> be a point on line <span class="tex-math">\overline{A_2A_3}</span>.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/riemannian-geometry/2023-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>with <span class="tex-math">d(A_2,p)=\lambda_2L_1</span>, <span class="tex-math">d(A_3,p)=\lambda_3\cdot L_1</span>. We also choose the counterpart in <span class="tex-math">\mathbb{R}^2</span>, then <span class="tex-math">d(A_1,p)\ge d(\bar{A}_1,\bar{p})</span>.</p>
<p>By this comparison, we have: <span class="tex-math tex-display">\begin{align*}
&amp;\lambda_1b^\gamma(\xi(t_1))+\lambda_2b^\gamma(\xi(t_2))-b^\gamma\bigl(\xi(\lambda_1t_1+\lambda_2t_2)\bigr)\\
&amp;\quad=\lim_{t\to\infty}\Bigl(d\bigl(\xi(\lambda_1t_1+\lambda_2t_2),\gamma(t)\bigr)-\lambda_1d\bigl(\xi(t_1),\gamma(t)\bigr)-\lambda_2d\bigl(\xi(t_2),\gamma(t)\bigr)\Bigr)\\
&amp;\quad\ge\lim_{t\to\infty}\Bigl(\bar{d}\bigl(\xi(\lambda_1t_1+\lambda_2t_2),\gamma(t)\bigr)-\lambda_1d\bigl(\xi(t_1),\gamma(t)\bigr)-\lambda_2d\bigl(\xi(t_2),\gamma(t)\bigr)\Bigr)\\
&amp;\quad=0.
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
