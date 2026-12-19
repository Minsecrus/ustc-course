---
title: "2022 年春季学期微分方程 II（H）第一次期中试卷"
---

# 2022 年春季学期微分方程 II（H）第一次期中试卷

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2022-spring-midterm1-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2022-spring-midterm1-h/2022-spring-midterm1-h.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>This exam is of full mark 120. <span class="tex-math">\nu</span> always stands for the outward unit normal vector on the boundary.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(The monotonicity formula of Green’s function)</strong> Suppose <span class="tex-math">u \in C^2(U)</span>, <span class="tex-math">U \subset \mathbb{R}^n</span> to be a bounded domain.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(15 marks)</strong> If <span class="tex-math">\Delta u \ge 0</span>, prove that for any ball <span class="tex-math">B_R(x_0) \subset\subset U</span>, we have: <span class="tex-math tex-display">u(x_0) \le \frac{1}{\operatorname{Vol}(\partial B_R(x_0))} \int_{\partial B_R(x_0)} u(y) \,\mathrm{d}y</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> If <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">B_1(0) \subset \mathbb{R}^n</span>, <span class="tex-math">0 &lt; r &lt; 1</span>, <span class="tex-math">D(r) = \int_{B_r(0)} |\nabla u|^2 \,\mathrm{d}x</span>. Prove that: <span class="tex-math tex-display">D'(r) = \frac{n-2}{r} D(r) + 2 \int_{\partial B_r(0)} \left(\frac{\partial u}{\partial \nu}\right)^2</span> <span class="exam-errata">（勘误：原文右端面积分漏写微元 <span class="tex-math">\mathrm{d}S</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Consider the Dirichlet problem: <span class="tex-math tex-display">\begin{cases}
\Delta u = 2 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> where <span class="tex-math">U</span> is a bounded domain with smooth boundary in <span class="tex-math">\mathbb{R}^n</span>. <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span> is a solution to it. Prove that:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(5 marks)</strong> <span class="tex-math">u &lt; 0</span> in <span class="tex-math">U</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(5 marks)</strong> <span class="tex-math">\dfrac{\partial u}{\partial \nu} &lt; 0</span> on <span class="tex-math">\partial U</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Let <span class="tex-math">\varphi = |\nabla u|^2 + \alpha u</span>, find the appropriate real number <span class="tex-math">\alpha</span>, such that <span class="tex-math">\varphi</span> attains its maximum over <span class="tex-math">\bar{U}</span> on <span class="tex-math">\partial U</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(10 marks)</strong> Consider a positive harmonic function <span class="tex-math">\Delta u = 0</span>, <span class="tex-math">u &gt; 0</span> in <span class="tex-math">B_1(0) \subset \mathbb{R}^n</span>, prove that there is a positive constant <span class="tex-math">C = C(n)</span>, such that: <span class="tex-math tex-display">|\nabla \log u| \le C</span> in <span class="tex-math">B_1(0)</span>.<span class="exam-errata">（勘误：此处区域写作 <span class="tex-math">B_1(0)</span>，对一般正调和函数 <span class="tex-math">|\nabla \log u|</span> 在边界附近可能无界，应为 <span class="tex-math">B_{1/2}(0)</span>（或任意 <span class="tex-math">B_r(0),\ 0 &lt; r &lt; 1</span>））</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(Integrate by parts)</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Consider the Neumann problem: <span class="tex-math tex-display">\begin{cases}
\Delta u + cu = f &amp; \text{in } U \\
\dfrac{\partial u}{\partial \nu} = \varphi &amp; \text{on } \partial U
\end{cases}</span> where <span class="tex-math">U</span> is a bounded domain in <span class="tex-math">\mathbb{R}^n</span> with smooth boundary, and <span class="tex-math">c \le 0</span>. Prove that if the solution exists, it is unique.<span class="exam-errata">（勘误：当 <span class="tex-math">c \equiv 0</span> 时解仅在相差常数意义下唯一，通常需 <span class="tex-math">c \le 0</span> 且 <span class="tex-math">c \not\equiv 0</span>（或 <span class="tex-math">c &lt; 0</span>））</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(10 marks)</strong> Suppose <span class="tex-math">U</span> to be a bounded domain in <span class="tex-math">\mathbb{R}^n</span>, and <span class="tex-math">U' \subset\subset U</span>. <span class="tex-math">u</span> is a solution to <span class="tex-math">\Delta u = f</span> in <span class="tex-math">U</span>. Prove that there is a positive constant <span class="tex-math">C \sim n, U, U'</span>, such that: <span class="tex-math tex-display">\int_{U'} \left(|\nabla^2 u|^2 + |\nabla u|^2\right) \,\mathrm{d}x \le C\left(\int_U \left(f^2 + u^2\right) \,\mathrm{d}x\right)</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(5 marks)</strong> Suppose <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">\mathbb{R}^n</span>, and <span class="tex-math">u \in L^2(\mathbb{R}^n)</span>. Prove that <span class="tex-math">u</span> is constant valued.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Consider the Dirichlet problem: <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } U \\
u = g &amp; \text{on } \partial U
\end{cases}</span> where <span class="tex-math">U \subset \mathbb{R}^n</span> is a bounded domain with smooth boundary. <span class="tex-math">u \in C^3(U) \cap C^1(\bar{U})</span> is a solution.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(4 marks)</strong> Suppose <span class="tex-math">R = \sup_{x \in \partial U} |x - x_0|</span>, <span class="tex-math">V(x) = \dfrac{|x - x_0|^2 - R^2}{2n}</span>. Verify that: <span class="tex-math">\Delta V = 1</span>, <span class="tex-math">V|_{\partial U} \le 0</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(6 marks)</strong> Let <span class="tex-math">f_+ = \max(f, 0)</span>, <span class="tex-math">f_- = \max(-f, 0)</span>. Prove that: <span class="tex-math tex-display">\begin{align*}
u(x) &amp;\ge (\sup f_+) V(x) + \inf g \\
u(x) &amp;\le (\inf f_+) V(x) + \sup g
\end{align*}</span> <span class="exam-errata">（勘误：原文第二式写作 <span class="tex-math">(\inf f_+)V(x) + \sup g</span>，应为 <span class="tex-math">-(\sup f_-)V(x) + \sup g</span>）</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(6 marks)</strong> Prove that there is a positive constant <span class="tex-math">C \sim U, f, g, n</span>, such that: <span class="tex-math tex-display">\sup_{\bar{U}} |\nabla u| \le C\left(1 + \sup_{\partial U} |\nabla u|\right)</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(10 marks)</strong> Let <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">\Omega = \{x \in \mathbb{R}^n \mid |x| &gt; 1\}</span>. <span class="tex-math">u \in L^2(\bar{\Omega})</span>, and <span class="tex-math">\lim_{|x|\to+\infty} u(x) = 0</span>. Prove that: <span class="tex-math tex-display">\max_{\Omega} |u| = \max_{\partial \Omega} |u|</span> <strong>Hint:</strong> Consider the set <span class="tex-math">B_R(0) \setminus B_1(0)</span>, <span class="tex-math">R</span> is sufficiently large.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Let <span class="tex-math">U \subset \mathbb{R}^n</span> to be a bounded domain with smooth boundary, <span class="tex-math">\varphi \in C^\infty(\bar{U})</span>. <span class="tex-math">u \in C^\infty(\bar{U})</span> is a solution to: <span class="tex-math tex-display">\begin{cases}
\Delta u = 1 &amp; \text{in } U \\
\dfrac{\partial u}{\partial \nu} + u = \varphi &amp; \text{on } \partial U
\end{cases}</span> Prove that:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>(6 marks)</strong> <span class="tex-math">\sup_{\bar{U}} |u| \le \sup_{\partial U} |\varphi| + C</span>. Where <span class="tex-math">C \sim n, U</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>(6 marks)</strong> Let <span class="tex-math">d_0 &gt; 0</span> is a small real number such that <span class="tex-math">U_{d_0} = \{x \in U \mid \operatorname{dist}(x, \partial U) \ge d_0\}</span> is nonempty. Prove that: <span class="tex-math tex-display">\sup_{U_{d_0}} |\nabla u| \le \frac{C_1}{d_0}</span> Where <span class="tex-math">C_1 \sim n, \sup_{\bar{U}} |u|</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>(7 marks)</strong> Prove that: <span class="tex-math tex-display">\sup_{\bar{U} \setminus U_{d_0}} |\nabla u| \le C_2</span> Where <span class="tex-math">C_2 \sim \varphi, u, U</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
