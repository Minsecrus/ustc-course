---
title: "2025 年春季学期现代偏微分方程第二次测验试卷"
---

# 2025 年春季学期现代偏微分方程第二次测验试卷

<div class="exam-links">

[下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2025-spring-midterm2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2025-spring-midterm2/2025-spring-midterm2.tex)

</div>

<div class="exam-body" v-pre>
<p><strong><span class="tex-math">\nu</span> always stands for the outward unit normal vector on the boundary, and <span class="tex-math">U, \Omega</span> is always a bounded domain in <span class="tex-math">\mathbb{R}^n</span>.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(Sobolev space)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> Suppose <span class="tex-math">|\log|x||^\alpha \in W^{1,2}(B_{\frac{1}{2}}(0))</span>, <span class="tex-math">B_{\frac{1}{2}}(0) \subseteq \mathbb{R}^2</span>. Show the range of <span class="tex-math">\alpha</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> Suppose <span class="tex-math">u \in W_0^{1,2}(U)</span>, <span class="tex-math">U</span> is an open bounded domain in <span class="tex-math">\mathbb{R}^n</span>. Prove that <span class="tex-math">u^+ \in W_0^{1,2}(U)</span>.</p>
<p>(hint: <span class="tex-math">u^+ = \lim_{\varepsilon\to 0} F_\varepsilon(u)</span>, <span class="tex-math">F_\varepsilon(z) := \begin{cases} (z^2 + \varepsilon^2)^{1/2} - \varepsilon, &amp; \text{if } z \ge 0, \\ 0, &amp; \text{if } z &lt; 0. \end{cases}</span>)</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(Morrey inequality)</strong> Let <span class="tex-math">u \in C^1(\mathbb{R}^n)</span>, prove the Morrey inequality in the following two steps:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> <span class="tex-math">\displaystyle\frac{1}{|B(x,r)|}\int_{B(x,r)} |u(x) - u(y)|\,\mathrm{d}y \le C(n)\int_{B(x,r)} \frac{|\nabla u(y)|}{|y - x|^{n-1}}\,\mathrm{d}y</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 Marks)</strong> <span class="tex-math">[u]_{C^\alpha(\mathbb{R}^n)} + |u|_{L^\infty(\mathbb{R}^n)} \le C(n)\|u\|_{W^{1,p}(\mathbb{R}^n)}</span>, where <span class="tex-math">p &gt; n</span>, <span class="tex-math">\alpha = 1 - \frac{n}{p}</span>. <span class="exam-errata">（勘误：常数实际上还依赖于 <span class="tex-math">p</span>，应为 <span class="tex-math">C(n,p)</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(20 Marks)</strong> Consider the equation <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U \subseteq \mathbb{R}^n,\ f \in L^2(U), \\
u \in W_0^{1,2}(U).
\end{cases}</span> Using the method of minimizing sequence to prove the existence (15 Marks) and uniqueness (5 Marks) of the weak solution.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(Fredholm alternative)</strong> Suppose <span class="tex-math">U = [0,1] \times [0,2]</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Consider the eigenvalue problem: <span class="tex-math tex-display">\begin{cases}
\Delta u + \lambda u = 0 &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> Find the eigenvalues <span class="tex-math">\lambda_k</span> and the corresponding eigenfunctions <span class="tex-math">u_k</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Consider the equation: <span class="tex-math tex-display">\begin{cases}
\Delta u + \frac{5\pi^2}{4}u = 2x + y + a &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> For which <span class="tex-math">a \in \mathbb{R}</span> does this equation exist at least one solution?</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">U \subseteq \mathbb{R}^n</span> a bounded domain, <span class="tex-math">U_T := U \times (0,T]</span>, <span class="tex-math">f \in C^1(U_T)</span>, <span class="tex-math">u \in C_1^2(U_T) \cap C(\overline{U_T})</span> solves the following equation: <span class="tex-math tex-display">\begin{cases}
u_t = \Delta u + f(x,t), &amp; \text{in } U_T, \\
u|_{t=0} = g, \\
u|_{\partial U} = \varphi.
\end{cases}</span> Prove that <span class="tex-math">|u| \le C</span> in <span class="tex-math">U_T</span>, where <span class="tex-math">C \sim |f|_{C^1}, |g|_{L^\infty}, |\varphi|_{L^\infty}</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">R &gt; 0</span>, <span class="tex-math">\rho &gt; 0</span>, <span class="tex-math">f \in C^1(U_{R,\rho})</span>, <span class="tex-math">U_{R,\rho} = \{(x,t) : |x|^2 + |t| \le (R+\rho)^2,\, t &gt; 0\}</span>, <span class="tex-math">U_R = \{(x,t) : |x|^2 + |t| \le R^2,\, t &gt; 0\}</span>, <span class="tex-math">u \in C_1^2(U_{R,\rho}) \cap C(\overline{U_{R,\rho}})</span> solves the following equation: <span class="tex-math tex-display">\begin{cases}
u_t = \Delta u + f(x,t), &amp; \text{in } U_{R,\rho}, \\
u|_{t=0} = g, \\
u|_{\partial U} = 0.
\end{cases}</span> <span class="exam-errata">（勘误：原文边界条件写作 <span class="tex-math">u|_{\partial U} = 0</span>，此处未定义 <span class="tex-math">U</span>，疑指 <span class="tex-math">U_{R,\rho}</span> 的抛物边界（<span class="tex-math">t &gt; 0</span> 部分）；且常数 <span class="tex-math">C</span> 通常还依赖于 <span class="tex-math">n, R, \rho</span> 及初值梯度 <span class="tex-math">|Dg|_{L^\infty}</span>）</span> Prove that <span class="tex-math">\exists\, C \sim |f|_{C^1}, |g|_{L^\infty}</span>, s.t. <span class="tex-math">|Du| \le C</span> in <span class="tex-math">U_R</span>.</p>
<p>(hint: <span class="tex-math">\varphi = \xi^2|Du|^2 + \alpha u^2 + \mathrm{e}^{\beta x_1}</span>, where <span class="tex-math">\xi = (R+\rho)^2 - |x|^2 - |t|</span>)</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 marks) (Moser iteration)</strong> Suppose <span class="tex-math">a_{ij}(x) \in L^\infty(B_R(0))</span>, <span class="tex-math">\lambda|\xi|^2 \le a_{ij}(x)\xi_i\xi_j \le \Lambda|\xi|^2</span>. Consider the equation: <span class="tex-math tex-display">\begin{cases}
-\displaystyle\sum_{i,j} (a_{ij}(x)u_i)_j = 0, &amp; \text{in } B_R(0), \\
u = 0, &amp; \text{on } \partial B_R(0).
\end{cases}</span> Assume <span class="tex-math">u &gt; 0</span>, <span class="tex-math">u \in C^\infty(B_R(0))</span> is a weak solution of this equation. <span class="exam-errata">（勘误：原文同时假设 <span class="tex-math">u &gt; 0</span> 与 <span class="tex-math">\partial B_R(0)</span> 上 <span class="tex-math">u = 0</span>，与极值原理矛盾（Moser 迭代仅需球内方程）；且指数 <span class="tex-math">\frac{np}{n-2}</span> 隐含 <span class="tex-math">n \ge 3</span>）</span> Prove that for any <span class="tex-math">p &gt; 1</span>, <span class="tex-math">\theta \in (0,1)</span>, we have: <span class="tex-math tex-display">\left(\int_{B_{\theta R}} u^{\frac{np}{n-2}}\,\mathrm{d}x\right)^{\frac{n-2}{np}} \le C\left(\int_{B_R} u^p\,\mathrm{d}x\right)^{\frac{1}{p}}</span> and give the expression of <span class="tex-math">C</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">a_{ij}(x) \in C^1(\overline{\Omega})</span>, <span class="tex-math">f \in L^2(\Omega)</span>, <span class="tex-math">\lambda|\xi|^2 \le a_{ij}(x)\xi_i\xi_j \le \Lambda|\xi|^2</span>. Consider the equation: <span class="tex-math tex-display">\begin{cases}
-\displaystyle\sum_{i,j} (a_{ij}(x)u_i)_j = f, &amp; \text{in } \Omega, \\
u = 0, &amp; \text{on } \partial\Omega.
\end{cases}</span> Assume <span class="tex-math">u \in H_0^1(\Omega)</span> is a weak solution of this equation. For any subset <span class="tex-math">V \subset\subset \Omega</span>, prove that: <span class="tex-math">u \in H^2(V)</span> and <span class="tex-math tex-display">\int_V |D^2 u|^2\,\mathrm{d}x \le C\int_{\Omega} (f^2 + u^2)\,\mathrm{d}x</span> where <span class="tex-math">C \sim V, \Omega, \text{coefficients of } L</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
