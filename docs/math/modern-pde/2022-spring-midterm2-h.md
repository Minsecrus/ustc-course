---
title: "2022 年春季学期微分方程 II（H）第二次期中试卷"
---

# 2022 年春季学期微分方程 II（H）第二次期中试卷

<div class="exam-links">

[下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2022-spring-midterm2-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2022-spring-midterm2-h/2022-spring-midterm2-h.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="tex-math">\nu</span> always stands for the outward unit normal vector on the boundary.</p>
</div>

## 1Basic part (19:00–21:30)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(Convolution)</strong> Suppose <span class="tex-math">\eta(x) \in C_0^\infty(B_1)</span>, <span class="tex-math">\eta(x) = \begin{cases} C_0 \mathrm{e}^{\frac{1}{|x|^2-1}}, &amp; |x| &lt; 1 \\ 0, &amp; |x| \ge 1 \end{cases}</span>, such that <span class="tex-math">\int_{\mathbb{R}^n} \eta(x) \,\mathrm{d}x = 1</span>. Let <span class="tex-math">f^\epsilon(x) = (\eta^\epsilon * f)(x)</span>, where <span class="tex-math">\eta^\epsilon(x) = \epsilon^{-n} \eta\left(\frac{x}{\epsilon}\right)</span>. Prove that:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>If <span class="tex-math">f \in C^0(U)</span>, then for any subset <span class="tex-math">V \subset\subset U</span>, we have: <span class="tex-math">f^\epsilon(x) \to f</span> in <span class="tex-math">V</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>If <span class="tex-math">f \in L^p_{\mathrm{loc}}(U)</span>, <span class="tex-math">1 &lt; p &lt; +\infty</span>. Prove that: <span class="tex-math">f^\epsilon(x) \to f</span> in <span class="tex-math">L^p_{\mathrm{loc}}(U)</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>If <span class="tex-math">f</span> is a convex function. Prove that <span class="tex-math">f^\epsilon(x)</span> is also a convex function.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>If <span class="tex-math">f(t) \in C^1_{\mathrm{loc}}(\mathbb{R})</span>, <span class="tex-math">f'(t) \ge 0</span>. Prove that <span class="tex-math">f^\epsilon(t)</span> is non-decreasing in <span class="tex-math">\mathbb{R}</span>.</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>If <span class="tex-math">f(t) \in C^0(U)</span>, <span class="tex-math">U \subset \mathbb{R}^n</span>. Prove that: <span class="tex-math tex-display">\left|\frac{\partial}{\partial x_i} f^\epsilon(x)\right| \le \frac{C}{\epsilon} \sup_{B(x,\epsilon)} |f|, \qquad
\left|\frac{\partial}{\partial \epsilon} f^\epsilon(x)\right| \le \frac{C}{\epsilon} \sup_{B(x,\epsilon)} |f|.</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">f(t)</span>，应为 <span class="tex-math">f(x)</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(Sobolev space)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>For which <span class="tex-math">\alpha \in \mathbb{R}</span>, <span class="tex-math">n \in \mathbb{N}</span> does the function <span class="tex-math">f(x) = \dfrac{|\ln |x||^\alpha}{|x|^2}</span> belong to <span class="tex-math">H^1(B_{\frac{1}{2}}^n(0))</span>?</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Prove the Trace Theorem: Assume <span class="tex-math">U</span> is bounded and <span class="tex-math">\partial U</span> is <span class="tex-math">C^1</span>. Then there exists a bounded linear operator <span class="tex-math">T : W^{1,p}(U) \to L^p(\partial U)</span>, such that:</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">Tu = u|_{\partial U}</span> if <span class="tex-math">u \in W^{1,p}(U) \cap C(\bar{U})</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\|Tu\|_{L^p(\partial U)} \le C\|u\|_{W^{1,p}(U)}</span>, for each <span class="tex-math">u \in W^{1,p}(U)</span>, with <span class="tex-math">C \sim n, p, U</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>State the Rellich-Kondrachov Compactness Theorem, and apply it to prove the Poincaré’s inequality: Let <span class="tex-math">U</span> be a bounded, connected, open subset of <span class="tex-math">\mathbb{R}^n</span>, <span class="tex-math">\partial U</span> is <span class="tex-math">C^1</span>, <span class="tex-math">1 \le p \le +\infty</span>. Then there exists <span class="tex-math">C \sim n, p, U</span>, such that <span class="tex-math tex-display">\|u - (u)_U\|_{L^p(U)} \le C \|Du\|_{L^p(U)}</span> for each <span class="tex-math">u \in W^{1,p}(U)</span>, where <span class="tex-math">(u)_U = \int_U u(x) \,\mathrm{d}x / |U|</span>.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>Assume <span class="tex-math">1 \le p &lt; \infty</span>, <span class="tex-math">U</span> is bounded, <span class="tex-math">u \in W^{1,p}(U)</span>. Prove that <span class="tex-math">u^+ \in W^{1,p}(U)</span> and <span class="tex-math tex-display">Du^+ = \begin{cases}
Du, &amp; \text{a.e. in } \{u &gt; 0\} \\
0, &amp; \text{a.e. in } \{u \le 0\}
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(Fredholm alternative)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Consider the eigenvalue problem: <span class="tex-math tex-display">\begin{cases}
\Delta u + \lambda u = 0 &amp; \text{in } U = [0, \pi] \times [0, \pi] \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> Find the first and the second eigenvalue <span class="tex-math">\lambda_1, \lambda_2</span> and the corresponding eigenfunctions <span class="tex-math">u_1, u_2</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Consider the equation: <span class="tex-math tex-display">\begin{cases}
\Delta u + 5u = x - a &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> For which <span class="tex-math">a \in \mathbb{R}</span> does this equation exist at least one solution?</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Consider the equation: <span class="tex-math tex-display">\begin{cases}
\Delta u + 3u = x^2 + y^2 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> Show that there exists a unique solution to this equation, and find the appropriate constant <span class="tex-math">C</span>, such that <span class="tex-math">\|u\|_{L^2(U)} \le C</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Suppose <span class="tex-math">a_{ij}(x) \in C^1(\bar{U})</span>, <span class="tex-math">\partial U \in C^1</span>, <span class="tex-math">f \in L^2(U)</span>, <span class="tex-math">\lambda |\xi|^2 \le a_{ij}(x)\xi_i \xi_j \le \Lambda |\xi|^2</span>, <span class="tex-math">c(x) \in L^\infty(U)</span>. Consider the equation: <span class="tex-math tex-display">\begin{cases}
-\displaystyle\sum_{i,j} \left(a_{ij}(x) u_i\right)_j + c(x)u = f, &amp; \text{in } U \\
u = 0, &amp; \text{on } \partial U
\end{cases}</span> Assume <span class="tex-math">u \in H_0^1(U)</span> is a weak solution of this equation.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>For any subset <span class="tex-math">V \subset\subset U</span>, prove that: <span class="tex-math tex-display">\int_V |Du|^2 \,\mathrm{d}x \le C \int_U \left(f^2 + u^2\right) \,\mathrm{d}x</span> where <span class="tex-math">C \sim V, U</span>, coefficients of <span class="tex-math">L</span>.<br />
<strong>Hint:</strong> Consider <span class="tex-math">v = \xi^2 u</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>For any <span class="tex-math">x_0 \in \partial U</span>, prove that: <span class="tex-math tex-display">\int_{B_r(x_0) \cap U} |Du|^2 \,\mathrm{d}x \le C \int_U \left(f^2 + u^2\right) \,\mathrm{d}x</span> where <span class="tex-math">C \sim r</span> and coefficients of <span class="tex-math">L</span>.<br />
<strong>Hint:</strong> Consider <span class="tex-math">v = \xi^2 u</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>For any subset <span class="tex-math">V \subset\subset U</span>, prove that: <span class="tex-math tex-display">\int_V |D^2 u|^2 \,\mathrm{d}x \le C \int_U \left(f^2 + u^2\right) \,\mathrm{d}x</span> where <span class="tex-math">C \sim V, U</span>, coefficients of <span class="tex-math">L</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(Maximum principle)</strong> Assume <span class="tex-math">U</span> is a bounded, smooth and convex open subset in <span class="tex-math">\mathbb{R}^2</span>. Consider the Dirichlet problem: <span class="tex-math tex-display">\begin{cases}
\Delta u = -2 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove that <span class="tex-math">u &gt; 0</span> in <span class="tex-math">U</span> and <span class="tex-math">\left.\dfrac{\partial u}{\partial \nu}\right|_{\partial U} &lt; 0</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">v = -\sqrt{u} &lt; 0</span> in <span class="tex-math">U</span>, then we have <span class="tex-math tex-display">\begin{cases}
v\Delta v = -\left(1 + |Dv|^2\right) &amp; \text{in } U \\
v = 0 &amp; \text{on } \partial U
\end{cases}</span> Prove that if <span class="tex-math">\varphi = v_{11} v_{22} - v_{12}^2 \ge 0</span> in <span class="tex-math">U</span>, then <span class="tex-math">\varphi \equiv 0</span> or <span class="tex-math">\varphi &gt; 0</span> in <span class="tex-math">U</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Based on (b), prove that <span class="tex-math">v</span> is strictly convex in <span class="tex-math">U</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 2Additional part (21:30–22:30)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>Consider a positive harmonic function <span class="tex-math">\Delta u + u = 0</span>, <span class="tex-math">u &gt; 0</span> in <span class="tex-math">B_1(0) \subset \mathbb{R}^n</span>, prove that there is a positive constant <span class="tex-math">C = C(n)</span>, such that: <span class="tex-math">|\nabla \log u| \le C</span> in <span class="tex-math">B_{\frac{1}{2}}(0)</span>.<span class="exam-errata">（勘误：原文称 <span class="tex-math">\Delta u + u = 0</span> 为 harmonic function，术语有误（<span class="tex-math">\Delta u = 0</span> 才是调和函数））</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Let <span class="tex-math">U \subset \mathbb{R}^n</span> to be a bounded domain with smooth boundary, <span class="tex-math">\varphi \in C^\infty(\bar{U})</span>. <span class="tex-math">u \in C^\infty(\bar{U})</span> is a solution to: <span class="tex-math tex-display">\begin{cases}
\Delta u = 1 &amp; \text{in } U \\
\dfrac{\partial u}{\partial \nu} = \varphi &amp; \text{on } \partial U
\end{cases}</span> Prove that:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove that there is a positive constant <span class="tex-math">C \sim U, g, n</span>, such that: <span class="tex-math tex-display">\sup_{\bar{U}} |Du| \le C\left(1 + \sup_{\partial U} |Du|\right)</span> <span class="exam-errata">（勘误：本题条件中无 <span class="tex-math">g</span>，疑为照搬期中一原题残余；此式常数可仅依赖 <span class="tex-math">n, U</span>）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">d_0 &gt; 0</span> is a small real number such that <span class="tex-math">U_{d_0} = \{x \in U \mid \operatorname{dist}(x, \partial U) \ge d_0\}</span> is nonempty. Prove that: <span class="tex-math tex-display">\sup_{U_{d_0}} |Du| \le \frac{C_1}{d_0}</span> Where <span class="tex-math">C_1 \sim n, \sup_{\bar{U}} |u|</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Prove that: <span class="tex-math tex-display">\sup_{\bar{U} \setminus U_{d_0}} |Du| \le C_2</span> Where <span class="tex-math">C_2 \sim \varphi, \sup_{\bar{U}} |u|, U</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
