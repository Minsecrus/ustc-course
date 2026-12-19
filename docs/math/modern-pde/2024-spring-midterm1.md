---
title: "2024 年春季学期现代偏微分方程第一次测验试卷"
---

# 2024 年春季学期现代偏微分方程第一次测验试卷

<div class="exam-links">

[下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2024-spring-midterm1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2024-spring-midterm1/2024-spring-midterm1.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">B_1 \subset \mathbb{R}^n</span>， <span class="tex-math tex-display">\begin{equation}
\tag{1}
\begin{cases}
\Delta u = |x|^2 - 1, &amp; \text{in } B_1, \\
u = 0, &amp; \text{on } \partial B_1.
\end{cases}
\end{equation}</span> 试求 <span class="tex-math">u(0)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 是有界光滑区域， <span class="tex-math tex-display">\begin{equation}
\tag{2}
\begin{cases}
\Delta u = f, &amp; \text{in } \Omega^c, \\
u = g, &amp; \text{on } \partial\Omega, \\
u = o(1), &amp; |x| \to \infty.
\end{cases}
\end{equation}</span> 求证该方程解唯一。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\Delta u + \sum_i \lambda_i u_i + u^\alpha = 0</span>，in <span class="tex-math">\mathbb{R}^n</span>，<span class="tex-math">n \ge 2</span>，<span class="tex-math">u \ge 0</span>，<span class="tex-math">1 \le \alpha \le \frac{n}{n-1}</span>，<span class="tex-math">\lambda_i</span> 为常数，求证 <span class="tex-math">u \equiv 0</span>。</p>
<p>(Hint: 采用 Serrin 技巧，乘 <span class="tex-math">\eta^r</span> 并积分，这里 <span class="tex-math">\eta</span> 是截断函数。)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 是星形域，<span class="tex-math">\partial\Omega \in C^1</span>，若 <span class="tex-math">p &gt; \frac{n+2}{n-2}</span>，求证： <span class="tex-math tex-display">\begin{equation}
\tag{3}
\begin{cases}
\Delta u + u^p = 0, &amp; \text{in } \Omega, \\
u = 0, &amp; \text{on } \partial\Omega
\end{cases}
\end{equation}</span> 的经典解 <span class="tex-math">u \in C^3(\Omega) \cap C^1(\overline{\Omega})</span>，<span class="tex-math">u &gt; 0</span> 不存在。</p>
<p>(Hint: 乘 <span class="tex-math">x \cdot \nabla u</span> 并积分。)</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设（30分） <span class="tex-math tex-display">\begin{equation}
\tag{4}
\begin{cases}
\Delta u = f, &amp; \text{in } \Omega, \\
\dfrac{\partial u}{\partial\nu} + u = g, &amp; \text{on } \partial\Omega.
\end{cases}
\end{equation}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求证：<span class="tex-math">|u|_{L^\infty(\Omega)} \le C\bigl(\operatorname{diam}(\Omega), |f|_{L^\infty}, |g|_{L^\infty}\bigr)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求证：<span class="tex-math">|Du|_{L^\infty(\Omega')} \le C(\Omega', \Omega, f, g)</span>，<span class="tex-math">\forall\,\Omega' \subset\subset \Omega</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求证：<span class="tex-math">|Du|_{L^\infty(\Omega)} \le C(\Omega, f, g)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 是有界凸区域，<span class="tex-math">u &gt; 0</span>，<span class="tex-math">\lambda_1 &gt; 0</span> 满足（10分） <span class="tex-math tex-display">\begin{equation}
\tag{5}
\begin{cases}
\Delta u + \lambda_1 u = 0, &amp; \text{in } \Omega, \\
u = 0, &amp; \text{on } \partial\Omega.
\end{cases}
\end{equation}</span> 若 <span class="tex-math">v = -\log u</span> 凸，求证 <span class="tex-math">D^2 v</span> 的秩为常数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\Delta u = f</span>，则对 <span class="tex-math">R &gt; 1</span> 有下列不等式成立：（20分） <span class="tex-math tex-display">\int_{B_{\frac{R}{2}}} |Du|^2\,\mathrm{d}x \le C_n \int_{B_R} (u^2 + f^2)\,\mathrm{d}x;</span> <span class="tex-math tex-display">\int_{B_{\frac{R}{2}}} |D^2 u|^2\,\mathrm{d}x \le C_n \int_{B_R} (u^2 + f^2)\,\mathrm{d}x.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">\mathbb{R}^n</span>，<span class="tex-math">u &gt; 0</span>，求证：<span class="tex-math">\sup_{B_R(0)} |D\log u| \le \frac{C(n)}{R}</span>。（10分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 是有界区域，若 <span class="tex-math">u \in C^3(\Omega) \cap C^1(\overline{\Omega})</span> 满足 <span class="tex-math">\sum_{i,j=1}^2 \bigl[(1 + |Du|^2)\delta_{ij} - u_i u_j\bigr]u_{ij} = 0</span>，则 <span class="tex-math">\phi = |Du|^2</span> 的最大值在边界 <span class="tex-math">\partial\Omega</span> 达到。（10分）</p>
</dd>
</dl>
</div>
