---
title: "2023 年春季学期微分方程 II 第一次期中试卷"
---

# 2023 年春季学期微分方程 II 第一次期中试卷

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2023-spring-midterm1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2023-spring-midterm1/2023-spring-midterm1.tex)

</div>

<div class="exam-body" v-pre>
<p><strong><span class="tex-math">\nu</span> always stands for the outward unit normal vector on the boundary, and <span class="tex-math">\Omega</span> is always a bounded domain in <span class="tex-math">\mathbb{R}^n</span>.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">B_{2R} \subseteq \mathbb{R}^n</span>, <span class="tex-math">u &gt; 0</span>. Prove that: <span class="tex-math tex-display">\sup_{B_R} |\nabla \log u| \le \frac{C_n}{R}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(15 marks)</strong> Suppose <span class="tex-math">\sum_{ij} a_{ij}(x)u_{ij} = 0</span> in <span class="tex-math">B_2(0) \subseteq \mathbb{R}^n</span>, <span class="tex-math">u &gt; 0</span>, <span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>, <span class="tex-math">a_{ij} \in C^1(\bar{B}_2)</span>. Prove that: <span class="tex-math tex-display">\sup_{B_1} |\nabla \log u| \le C\bigl(n, |a_{ij}|_{C^1(\bar{B}_2)}, \lambda, \Lambda\bigr).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(10 marks)</strong> Consider <span class="tex-math">Lu = a_{ij}(x)u_{ij} + b_i(x)u_i + c(x)u</span>, <span class="tex-math">\lambda I \le (a_{ij}) \le \Lambda I</span>, <span class="tex-math">\max_{\overline{\Omega}}|a_{ij}| + \max_{\overline{\Omega}}|b_i| \le \Lambda</span>, <span class="tex-math">f \in C(\overline{\Omega})</span>, <span class="tex-math">\varphi \in C(\partial\Omega)</span>, <span class="tex-math">c(x) \le 0</span>. If <span class="tex-math">u \in C^2(\Omega) \cap C(\overline{\Omega})</span> solves the equation: <span class="tex-math tex-display">\begin{cases}
Lu = f &amp; \text{in } \Omega, \\
u = \varphi &amp; \text{on } \partial\Omega,
\end{cases}</span> prove that <span class="tex-math">\max_{\overline{\Omega}}|u(x)| \le \max_{\partial\Omega}|\varphi| + C\max_{\overline{\Omega}}|f|</span>.</p>
<p>(Hint: We can assume <span class="tex-math">\Omega \subseteq \{0 &lt; x_1 &lt; d\}</span>, and consider <span class="tex-math">w = u + (\mathrm{e}^{\alpha d} - \mathrm{e}^{\alpha x_1})F</span>.)</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(5 marks)</strong> Consider the equation <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } \Omega^c, \\
u = \varphi &amp; \text{on } \partial\Omega, \\
u \to 0 &amp; \text{as } |x| \to \infty.
\end{cases}</span> Prove the uniqueness of the solution.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(20 marks)</strong> Consider the equation <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } \Omega, \\
u = \varphi &amp; \text{on } \partial\Omega.
\end{cases}</span> Assume that <span class="tex-math">u \in C^2(\Omega) \cap C(\overline{\Omega})</span>, <span class="tex-math">\varphi \in C^1(\overline{\Omega})</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Reduce the gradient estimates to the boundary gradient estimates. That is: <span class="tex-math tex-display">\sup_{\Omega} |\nabla u| \le C\Bigl(\sup_{\partial\Omega} |\nabla u| + 1\Bigr),</span> where <span class="tex-math">C</span> depends on <span class="tex-math">|f|_{C^0}, |\varphi|_{C^0}, \Omega</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(15 marks)</strong> Prove the boundary gradient estimates. That is: <span class="tex-math">\sup_{\partial\Omega} |\nabla u| \le C</span>, where <span class="tex-math">C</span> depends on <span class="tex-math">|f|_{C^1}, |\varphi|_{C^1}, \Omega</span>.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(Green function)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Find the Green function <span class="tex-math">G(x,y)</span> in <span class="tex-math">B_R(0) \subset \mathbb{R}^2</span>, and calculate <span class="tex-math">\frac{\partial G(x,y)}{\partial \nu_y}</span>, <span class="tex-math">y \in \partial B_R(0)</span>.</p>
<p><strong>Hint:</strong> <span class="tex-math">\Gamma(x,y) = \frac{1}{2\pi}\log|x - y|</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(15 marks)</strong> Suppose that <span class="tex-math">\Omega \subset \mathbb{R}^n</span> is a <span class="tex-math">C^1</span> bounded domain, <span class="tex-math">G(x,y)</span> is the Green function on <span class="tex-math">\Omega</span>, <span class="tex-math">f \in C(\overline{\Omega})</span>, <span class="tex-math">\varphi \in C(\partial\Omega)</span>. Consider the equation: <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } \Omega, \\
u = \varphi &amp; \text{on } \partial\Omega.
\end{cases}</span> Prove that <span class="tex-math">u(x) = \int_{\Omega} G(x,y)f(y)\,\mathrm{d}y + \int_{\partial\Omega} \varphi(y)\frac{\partial G(x,y)}{\partial \nu_y}\,\mathrm{d}\sigma_y</span>.</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>(integration by parts)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Consider the equation: <span class="tex-math tex-display">\begin{cases}
\Delta u = 2 &amp; \text{in } \Omega, \\
u = 0 &amp; \text{on } \partial\Omega.
\end{cases}</span> Prove that: <span class="tex-math">\frac{n-2}{2}\int_{\Omega}|Du|^2\,\mathrm{d}x + \frac{1}{2}\int_{\partial\Omega}(x\cdot\nu)|Du|^2\,\mathrm{d}\sigma = -2n\int_{\Omega} u\,\mathrm{d}x</span>.</p>
<p><strong>Hint:</strong> Multiply <span class="tex-math">(x \cdot Du)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Assume that <span class="tex-math">\Omega' \subset\subset \Omega</span>, <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">\Omega</span>, <span class="tex-math">u \in L^2(\Omega)</span>. Prove that: <span class="tex-math tex-display">\int_{\Omega'} |Du|^2\,\mathrm{d}x \le C\bigl(n, \operatorname{dist}(\Omega', \Omega)\bigr)\int_{\Omega} u^2\,\mathrm{d}x.</span> <strong>Hint:</strong> Multiply <span class="tex-math">u\xi^2</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Assume that <span class="tex-math">\Omega' \subset\subset \Omega</span>, <span class="tex-math">\Delta u = f</span> in <span class="tex-math">\Omega</span>, <span class="tex-math">u \in L^2(\Omega)</span>, <span class="tex-math">f \in L^2(\Omega)</span>. Prove that: <span class="tex-math tex-display">\int_{\Omega'} |D^2 u|^2\,\mathrm{d}x \le C\bigl(n, \operatorname{dist}(\Omega', \Omega)\bigr)\int_{\Omega} f^2 + u^2\,\mathrm{d}x.</span></p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Assume that <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">B_2</span>, <span class="tex-math">u &gt; 0</span>. Prove that: <span class="tex-math tex-display">\int_{B_1} |D\log u|^2\,\mathrm{d}x \le C(n).</span> <strong>Hint:</strong> Multiply <span class="tex-math">u^{-1}\xi^2</span>.</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><strong>(Critical index problem) (15 marks)</strong></p>
<p>Assume that <span class="tex-math">1 &lt; \alpha &lt; \frac{n-2}{n+2}</span>, <span class="tex-math">u &gt; 0</span>. <span class="exam-errata">（勘误：此处分子分母疑写反，应为 <span class="tex-math">1 &lt; \alpha &lt; \frac{n+2}{n-2}</span>（<span class="tex-math">n \ge 3</span>；当 <span class="tex-math">n \ge 3</span> 时 <span class="tex-math">\frac{n-2}{n+2} &lt; 1</span>，区间为空））</span> Consider the equation: <span class="tex-math">\Delta u + u^\alpha = 0</span> in <span class="tex-math">\mathbb{R}^n</span>. Multiply this equation by <span class="tex-math">u^a\Delta u</span> and find the appropriate constant <span class="tex-math">a</span>, such that we can prove: <span class="tex-math tex-display">u^{a-2}|Du|^4 \le \partial_i\bigl(C_1 u^{a-1}|Du|^2 u_i + C_2 u^{a+\alpha} u_i + C_3 u^a u_{ij} u_j\bigr).</span></p>
</dd>
</dl>
</div>
