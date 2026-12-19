---
title: "2023 年春季学期微分方程 II 第二次期中试卷"
---

# 2023 年春季学期微分方程 II 第二次期中试卷

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2023-spring-midterm2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2023-spring-midterm2/2023-spring-midterm2.tex)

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
<p><strong>(Fredholm alternative)</strong> Suppose <span class="tex-math">U = [0,\pi] \times [0,2\pi]</span>.</p>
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
\Delta u + \frac{5}{4}u = 2x + y + a &amp; \text{in } U, \\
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
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">\eta(x) \in C_0^\infty(\mathbb{R})</span>, <span class="tex-math tex-display">\eta(x) = \begin{cases}
C_0 \mathrm{e}^{\frac{1}{|x|^2 - 1}}, &amp; |x| &lt; 1, \\
0, &amp; |x| \ge 1,
\end{cases}</span> such that <span class="tex-math">\int_{\mathbb{R}} \eta(x)\,\mathrm{d}x = 1</span>. Let <span class="tex-math">f^\varepsilon(x) = (\eta^\varepsilon* f)(x)</span>, where <span class="tex-math">\eta^\varepsilon(x) = \varepsilon^{-n}\eta\!\left(\frac{x}{\varepsilon}\right)</span>, <span class="exam-errata">（勘误：此处为一维情形，应为 <span class="tex-math">\eta^\varepsilon(x) = \varepsilon^{-1}\eta\left(\frac{x}{\varepsilon}\right)</span>）</span> <span class="tex-math">f \in C^{0,1}(\mathbb{R})</span>, <span class="tex-math">f'(t) \ge 0</span> and <span class="tex-math">f</span> is a convex function. Prove that: <span class="tex-math tex-display">\frac{\mathrm{d}f^\varepsilon(t)}{\mathrm{d}t} \ge 0, \quad \frac{\mathrm{d}^2 f^\varepsilon(t)}{\mathrm{d}t^2} \ge 0.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">u \in H_0^1(\Omega)</span> is a super-solution in the following sense: <span class="tex-math tex-display">\int_{\Omega} \sum_{i,j} a_{ij} u_i v_j \,\mathrm{d}x \ge 0,</span> for any <span class="tex-math">v \ge 0</span> in <span class="tex-math">\Omega</span> and <span class="tex-math">v \in H_0^1(\Omega)</span>, where <span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>. Prove that <span class="tex-math">u^+ := \max\{u, 0\}</span> is also a super-solution.</p>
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
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">a_{ij}(x) \in C^1(\overline{\Omega})</span>, <span class="tex-math">\partial\Omega \in C^1</span>, <span class="tex-math">f \in L^2(\Omega)</span>, <span class="tex-math">\lambda|\xi|^2 \le a_{ij}(x)\xi_i\xi_j \le \Lambda|\xi|^2</span>. Consider the equation: <span class="tex-math tex-display">\begin{cases}
-\displaystyle\sum_{i,j} (a_{ij}(x)u_i)_j = f, &amp; \text{in } \Omega, \\
u = 0, &amp; \text{on } \partial\Omega.
\end{cases}</span> Assume <span class="tex-math">u \in H_0^1(\Omega)</span> is a weak solution of this equation. For any subset <span class="tex-math">V \subset\subset \Omega</span>, prove that: <span class="tex-math">u \in H^2(V)</span> and <span class="tex-math tex-display">\int_V |D^2 u|^2\,\mathrm{d}x \le C\int_{\Omega} (f^2 + u^2)\,\mathrm{d}x</span> where <span class="tex-math">C \sim V, \Omega, \text{coefficients of } L</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
