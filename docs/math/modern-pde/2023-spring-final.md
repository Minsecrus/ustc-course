---
title: "2023 年春季学期微分方程 II 期末试卷"
---

# 2023 年春季学期微分方程 II 期末试卷

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong><span class="tex-math">\nu</span> always stands for the outward unit normal vector on the boundary, and <span class="tex-math">U</span> is always a bounded domain in <span class="tex-math">\mathbb{R}^n</span>.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(25 Marks)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> Consider <span class="tex-math">\Delta u = 0</span>, <span class="tex-math">u &gt; 0</span> in <span class="tex-math">B_1(0) \subseteq \mathbb{R}^n</span>, <span class="tex-math">u \in C^3</span>. Prove that <span class="tex-math">\sup_{B_{\frac{1}{2}}(0)} |D\log u| \le C_n</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(15 Marks)</strong> Consider <span class="tex-math">u_t = \Delta u</span>, <span class="tex-math">u &gt; 0</span> in <span class="tex-math">U_T</span>, <span class="tex-math">u \in C_2^3(U_T)</span>, <span class="tex-math">V \subset\subset U</span> is connected. Then for each <span class="tex-math">0 &lt; t_1 &lt; t_2 \le T</span>, we have <span class="tex-math">\sup_V u(\cdot, t_1) \le C\inf_V u(\cdot, t_2)</span>, where <span class="tex-math">C</span> depends on <span class="tex-math">V, t_1, t_2, n</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(20 Marks)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(5 Marks)</strong> Consider <span class="tex-math tex-display">\begin{cases}
\Delta u = 1 &amp; \text{in } U \subseteq \mathbb{R}^n, \\
u = 0 &amp; \text{on } \partial U,
\end{cases}</span> <span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>, denote <span class="tex-math">d = \operatorname{diam}(U)</span>, prove that: <span class="tex-math">-\frac{d^2}{2n} \le u \le 0</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(5 Marks)</strong> Consider <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } U \subseteq \mathbb{R}^n, \\
u = \varphi &amp; \text{on } \partial U.
\end{cases}</span> Prove that <span class="tex-math">\max_{\overline{U}}|u(x)| \le \max_{\partial U}|\varphi| + C\max_{\overline{U}}|f|</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> Consider <span class="tex-math">\Delta u = f</span> in <span class="tex-math">U \subseteq \mathbb{R}^n</span>, <span class="tex-math">f \in C^1(\overline{U})</span>, <span class="tex-math">u \in C^3(U) \cap C^1(\overline{U})</span>. Prove that <span class="tex-math">\sup_{\overline{U}}|Du(x)| \le C\bigl(1 + \sup_{\partial U}|Du|\bigr)</span>, where <span class="tex-math">C \sim U, f, n</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(15 Marks)</strong> Let <span class="tex-math">u \in H^1(B_1(0))</span>, <span class="tex-math">B_1(0) \subseteq \mathbb{R}^2</span>, <span class="tex-math">f(x_1, x_2) = x_1 + x_2^2</span>, <span class="tex-math">W = \{u \in H^1(B_1(0)) : u - f \in H_0^1(B_1(0))\}</span>. Compute <span class="tex-math">\inf_{u\in W}\int_{B_1(0)} |Du|^2\,\mathrm{d}x</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(35 marks)</strong> Let <span class="tex-math">T &gt; 0</span>, <span class="tex-math">U_T = U \times (0, T]</span>. Assume the functions <span class="tex-math">w_k</span> are normalized eigenfunctions for <span class="tex-math">-\Delta</span> in <span class="tex-math">H_0^1(U)</span> such that <span class="tex-math">\{w_k\}_{k=1}^\infty</span> is an orthonormal basis of <span class="tex-math">L^2(U)</span>. Assume <span class="tex-math">0 \le t \le T</span>, <span class="tex-math">u_m(x,t) = \sum_{k=1}^m d_k(t)w_k(x)</span> satisfy <span class="tex-math">d_k(0) = (g, w_k)</span> and <span class="tex-math tex-display">\int_U \bigl(u_m'(x,t)w_k(x) + \nabla u_m \nabla w_k\bigr)\,\mathrm{d}x = \int_U f w_k\,\mathrm{d}x, \quad 1 \le k \le m</span> where <span class="tex-math">f \in L^2(0,T; L^2(U))</span>, <span class="tex-math">g \in L^2(U)</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Prove that: <span class="tex-math tex-display">\sup_{0\le t\le T} \|u_m(\cdot,t)\|_{L^2(U)} + \|u_m\|_{L^2(0,T;H_0^1(U))} \le C\bigl(\|g\|_{L^2(U)} + \|f\|_{L^2(0,T;L^2(U))}\bigr)</span> where <span class="tex-math">C \sim U, T</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(5 marks)</strong> If <span class="tex-math">g \in H_0^1(U)</span>, prove that: <span class="tex-math">\|u_m(\cdot,0)\|_{H_0^1(U)} \le \|g\|_{H_0^1(U)}</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">f \in L^2(0,T; H^2(U))</span>, <span class="tex-math">g \in H_0^1(U)</span>. Assume <span class="tex-math">u \in L^2(0,T; H_0^1(U))</span>, <span class="tex-math">u' \in L^2(0,T; H^{-1}(U))</span> be a weak solution to: <span class="tex-math tex-display">\begin{cases}
u_t = \Delta u + f(x,t) &amp; (x,t) \in U_T, \\
u(x,t) = 0 &amp; (x,t) \in \partial U \times [0,T], \\
u(x,0) = g(x) &amp; x \in U.
\end{cases}</span> Prove that: <span class="tex-math tex-display">\operatorname*{ess\,sup}_{0\le t\le T} \|u(\cdot,t)\|_{H_0^1(U)} \le C\bigl(\|g\|_{H_0^1(U)} + \|f\|_{L^2(0,T;L^2(U))}\bigr)</span> where <span class="tex-math">C \sim U, T</span>.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><strong>(10 marks)</strong> If <span class="tex-math">g \in H^2(U) \cap H_0^1(U)</span>, <span class="tex-math">f \in H^1(0,T; L^2(U))</span>, prove that: <span class="tex-math tex-display">\operatorname*{ess\,sup}_{0\le t\le T} \|u_m'(\cdot,t)\|_{L^2(U)}^2 \le C\bigl(\|g\|_{H^2(U)}^2 + \|f\|_{H^1(0,T;L^2(U))}^2\bigr)</span> where <span class="tex-math">C \sim U, T</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(15 marks)</strong> Suppose <span class="tex-math">a_{ij}(x,t) \in C^1(\overline{U \times \mathbb{R}_+})</span>, <span class="tex-math">\lambda|\xi|^2 \le a_{ij}(x,t)\xi_i\xi_j \le \Lambda|\xi|^2</span>, <span class="tex-math">c(x,t) \in L^\infty(U \times \mathbb{R}_+)</span>, <span class="tex-math">g \in H_0^1(U)</span>, <span class="tex-math">h \in L^2(U)</span>. Assume <span class="tex-math">u \in C^\infty(U \times \mathbb{R}_+)</span> is a solution to: <span class="tex-math tex-display">\begin{cases}
u_{tt} = \displaystyle\sum_{i,j} (a_{ij}(x,t)u_i)_j + c(x,t)u &amp; \text{in } U \times \mathbb{R}_+, \\
u = 0 &amp; \text{on } \partial U, \\
u = g,\ u_t = h &amp; t = 0.
\end{cases}</span> Prove that: <span class="tex-math tex-display">\int_U (u^2 + |Du|^2 + u_t^2)\,\mathrm{d}x \le \mathrm{e}^{Ct}\int_U (g^2 + |Dg|^2 + h^2)\,\mathrm{d}x</span> where <span class="tex-math">C \sim U, \text{coefficients of } L</span>. <span class="exam-errata">（勘误：不等式右端一般需含前置常数（依赖于 <span class="tex-math">\lambda, \Lambda</span>），即 <span class="tex-math">C_1\mathrm{e}^{Ct}</span>）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(10 marks)</strong> Assume <span class="tex-math">u \in C^\infty(\mathbb{R}^n \times \mathbb{R}_+)</span> is a solution of <span class="tex-math">u_{tt} = \Delta u</span> in <span class="tex-math">\mathbb{R}^n \times \mathbb{R}_+</span>. If <span class="tex-math">u = u_t = 0</span> in <span class="tex-math">B_R(0) \times \{t = 0\}</span>, prove that: <span class="tex-math">u = 0</span> in <span class="tex-math">\{(x,t) : |x| + t &lt; R\}</span>.</p>
</dd>
</dl>
</div>
