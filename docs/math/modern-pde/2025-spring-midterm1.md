---
title: "2025 年春季学期现代偏微分方程第一次测验试卷"
---

# 2025 年春季学期现代偏微分方程第一次测验试卷

<div class="exam-links">

[下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2025-spring-midterm1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2025-spring-midterm1/2025-spring-midterm1.tex)

</div>

<div class="exam-body" v-pre>
<p><strong><span class="tex-math">\nu</span> always stands for the unit outward normal vector on the boundary, and <span class="tex-math">U</span> is always a bounded <span class="tex-math">C^1</span> domain in <span class="tex-math">\mathbb{R}^n</span>.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>1.(Sobolev space)</strong></p>
<p><strong>(a)(10 Marks)</strong> Suppose <span class="tex-math">B_1(0) \subset \mathbb{R}^n</span>, for what values of <span class="tex-math">\alpha</span> does <span class="tex-math">|x|^\alpha \in W^{1,2}(B_1(0))</span>?</p>
<p><strong>(b)(10 Marks)</strong> Denote <span class="tex-math">\Omega = \{(x,y) : 0 &lt; x &lt; 1, 0 &lt; y &lt; x^2\}</span>, <span class="tex-math">p &gt; 6</span>. Then for what values of <span class="tex-math">\alpha</span> does <span class="tex-math">v(x,y) = x^\alpha \in W^{1,2}(\Omega) \setminus L^p(\Omega)</span>?</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>2.(Integration by parts)</strong></p>
<p><strong>(a)(10 Marks)</strong> Consider <span class="tex-math tex-display">\Delta u = f \quad \text{a.e. in } U</span> where <span class="tex-math">u \in W^{2,2}(U)</span>, <span class="tex-math">f \in L^2(U)</span>. Prove that: for any <span class="tex-math">V \Subset U</span>, we have <span class="tex-math">\int_V |\nabla u|^2\,dx \le C \int_U (u^2 + f^2)\,dx</span>, where <span class="tex-math">C</span> depends only on <span class="tex-math">n, \operatorname{dist}(V, \partial U)</span>.</p>
<p><strong>Hint:</strong> Multiply <span class="tex-math">u\xi^2</span>.</p>
<p><strong>(b)(10 Marks)</strong> Suppose <span class="tex-math">\alpha \in \mathbb{R}</span> and <span class="tex-math">u \in C^2(\mathbb{R}^n)</span> be a positive solution to <span class="tex-math">\Delta u + u^\alpha = 0</span> in <span class="tex-math">\mathbb{R}^n</span>. Denote <span class="tex-math">\eta \in C_0^\infty(B_{2R}(0))</span> such that <span class="tex-math">\eta = 1</span> in <span class="tex-math">B_R(0)</span>, <span class="tex-math">0 \le \eta \le 1</span> and <span class="tex-math">|\nabla \eta| \le \frac{C_n}{R}</span>. For any <span class="tex-math">a \in \mathbb{R}</span>, <span class="tex-math">p &gt; 4</span>, prove that <span class="tex-math tex-display">\int u^{a+2\alpha}\eta^p\,dx \le C_1 \int u^{a-2}|\nabla u|^4\eta^p\,dx + \frac{C_2}{R^4} \int u^{a+2}\eta^{p-4}\,dx</span> where <span class="tex-math">C_1, C_2</span> depends only on <span class="tex-math">n, a, \alpha, p</span>.</p>
<p><strong>Hint:</strong> Multiply <span class="tex-math">u^{a+\alpha}\eta^p</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>3.(Properties of harmonic function)</strong></p>
<p>Suppose <span class="tex-math">u \in C^\infty(B_R)</span> is a solution to <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">B_R \subseteq \mathbb{R}^n</span>.</p>
<p><strong>(a)(10 Marks)</strong> Prove that <span class="tex-math">\displaystyle \sup_{B_{\frac{R}{2}}} |Du| \le \frac{C_n}{R} \sup_{B_R} |u|</span>.</p>
<p><strong>(b)(10 Marks)</strong> Assume additionally <span class="tex-math">u &gt; 0</span> in <span class="tex-math">B_R</span>, prove that <span class="tex-math">\displaystyle \sup_{B_{\frac{R}{2}}} |\nabla \log u| \le \frac{C_n}{R}</span>.</p>
<p><strong>(c)(10 Marks)</strong> Consider equation <span class="tex-math tex-display">\begin{cases}
    \Delta u(x,y) = xy &amp; \text{in } B_1(0) \subseteq \mathbb{R}^2, \\
    u = 0 &amp; \text{on } \partial B_1(0).
  \end{cases}</span> Compute <span class="tex-math">u(0)</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>4.(Strong maximum principle)</strong></p>
<p><strong>(a)(5 Marks)</strong> Suppose <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span> is a solution to <span class="tex-math tex-display">\begin{cases}
    \Delta u = -2 &amp; \text{in } U \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> Prove that <span class="tex-math">u &gt; 0</span> in <span class="tex-math">U</span> and <span class="tex-math">\frac{\partial u}{\partial \nu} &lt; 0</span> on <span class="tex-math">\partial U</span>.</p>
<p><strong>(b)(10 Marks)</strong> Suppose <span class="tex-math">\Omega \subseteq \mathbb{R}^2</span> is a connected domain and <span class="tex-math">u \in C^4(\Omega)</span> satisfies <span class="tex-math">\Delta u = f &gt; 0</span> in <span class="tex-math">\Omega \subseteq \mathbb{R}^2</span>. If <span class="tex-math">f \in C^2(\Omega)</span> and <span class="tex-math">\frac{1}{f(x)}</span> is convex, prove that <span class="tex-math">\operatorname{Rank}(D^2 u) \equiv \mathrm{Constant}</span> in <span class="tex-math">\Omega</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>5.(<span class="tex-math">C^0</span> estimate)</strong></p>
<p><strong>(a)(10 Marks)</strong> Suppose <span class="tex-math">u \in C^2(U) \cap C(\bar{U})</span> is a solution to <span class="tex-math tex-display">\begin{cases}
    \Delta u = f &amp; \text{in } U \subseteq \mathbb{R}^n \\
    u = \phi &amp; \text{on } \partial U
  \end{cases}</span> where <span class="tex-math">f \in C(\bar{U})</span>, <span class="tex-math">\phi \in C(\partial U)</span>. Prove that <span class="tex-math">\sup\limits_{\bar{U}} |u| \le \sup\limits_{\partial U} |\phi| + \frac{d^2}{2n} \sup\limits_{\bar{U}} |f|</span>, where <span class="tex-math">d = \operatorname{diam}(U)</span>.</p>
<p><strong>(b)(5 Marks)</strong> Suppose <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span> is a solution to <span class="tex-math tex-display">\begin{cases}
    \Delta u = 0 &amp; \text{in } U \\
    \frac{\partial u}{\partial \nu} = -u + \phi &amp; \text{on } \partial U
  \end{cases}</span> where <span class="tex-math">\phi \in C(\partial U)</span>. Prove <span class="tex-math">\sup\limits_{\bar{U}} |u| \le \sup\limits_{\partial U} |\phi|</span>.</p>
<p><strong>(c)(10 Marks)</strong> Suppose <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span> is a solution to <span class="tex-math tex-display">\begin{cases}
    \Delta u = f &amp; \text{in } U \\
    \frac{\partial u}{\partial \nu} = -u + \phi &amp; \text{on } \partial U
  \end{cases}</span> where <span class="tex-math">f \in C(\bar{U})</span>, <span class="tex-math">\phi \in C(\partial U)</span>. Prove <span class="tex-math">\sup\limits_{\bar{U}} |u| \le \sup\limits_{\partial U} |\phi| + \frac{d^2}{2n} \sup\limits_{\bar{U}} |f|</span>, where <span class="tex-math">d = \operatorname{diam}(U)</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>6.(<span class="tex-math">C^1</span> estimate)</strong></p>
<p><strong>Remark: Select one question from (b) and (c) to answer!!</strong></p>
<p>Suppose <span class="tex-math">u \in C^3(U) \cap C^1(\bar{U})</span> is a solution to <span class="tex-math tex-display">\begin{cases}
    \Delta u = f &amp; \text{in } U \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> where <span class="tex-math">f \in C^1(\bar{U})</span>.</p>
<p><strong>(a)(10 Marks)</strong> Prove that <span class="tex-math tex-display">\sup_{\bar{U}} |\nabla u| \le C\left(1 + \sup_{\partial U} |\nabla u|\right),</span> where <span class="tex-math">C</span> depends only on <span class="tex-math">n, |f|_{C^1(\bar{U})}, \operatorname{diam}(U)</span>.</p>
<p><strong>Hint:</strong> Consider <span class="tex-math">\varphi = |\nabla u|^2 + \alpha u^2 + \beta |x|^2</span>.</p>
<p><strong>(b)(Optional:10 Marks)</strong> For any <span class="tex-math">V \Subset U</span>, prove that <span class="tex-math tex-display">\sup_{\bar{V}} |\nabla u| \le C,</span> where <span class="tex-math">C</span> depends only on <span class="tex-math">n, |f|_{C^1(\bar{U})}, \operatorname{dist}(V, \partial U)</span>.</p>
<p><strong>Hint:</strong> Consider <span class="tex-math">\varphi = \xi^2 |\nabla u|^2 + \alpha u^2 + \beta |x|^2</span>.</p>
<p><strong>(c)(Optional:10 Marks)</strong> Assume additionally that <span class="tex-math">U</span> satisfies the uniform exterior sphere property. Prove that <span class="tex-math">\sup\limits_{\partial U} |\nabla u| \le C</span>, where <span class="tex-math">C</span> depends only on <span class="tex-math">n, |f|_{C^1(\bar{U})}, U</span>.</p>
</dd>
</dl>
</div>
