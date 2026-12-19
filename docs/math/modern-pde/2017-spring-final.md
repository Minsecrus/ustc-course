---
title: "2017 年春季学期微分方程 II 期末试卷"
---

# 2017 年春季学期微分方程 II 期末试卷

<div class="exam-links">

**试题** / [答案](/math/modern-pde/2017-spring-final-answers) / [试题+答案](/math/modern-pde/2017-spring-final-with-answers) · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2017-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2017-spring-final/2017-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注 1：</strong>本试卷中，<span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界 <span class="tex-math">C^\infty</span> 的有界开集. 称开集 <span class="tex-math">V \subset\subset U</span>，是指 <span class="tex-math">\overline{V} \subset U</span>，且 <span class="tex-math">\overline{V}</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的紧集.</p>
<p><strong>注 2：</strong><span class="tex-math">C_1^2(U \times (0, \infty)) := \{u : U \times (0, \infty) \to \mathbb{R}\mid u, \partial_{x_i} u, \partial_{x_i x_j} u, \partial_t u \in C(U \times (0, \infty))\}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意 <span class="tex-math">u, v \in H_0^1(U)</span>，定义双线性型（20分） <span class="tex-math tex-display">B[u, v] := \int_U Du \cdot Dv + \sum_{i=1}^n b^i(x) u_{x_i} v + cuv\,\mathrm{d}x,</span> 其中 <span class="tex-math">b^i, c \in L^\infty(U)</span>.</p>
<p>证明：存在常数 <span class="tex-math">\alpha, \beta &gt; 0</span>，<span class="tex-math">\gamma \ge 0</span>，使得对任意 <span class="tex-math">u, v \in H_0^1(U)</span>，成立不等式：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|B[u, v]| \le \alpha \|u\|_{H_0^1(U)} \|v\|_{H_0^1(U)}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\beta \|u\|_{H_0^1(U)}^2 \le B[u, u] + \gamma \|u\|_{L^2(U)}^2</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">U = (0, 1)</span>.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方程 <span class="tex-math tex-display">\begin{cases}
      u'' + \lambda u = 0 &amp; \text{in } U, \\
      u = 0 &amp; \text{on } \partial U.
    \end{cases}</span> 在 <span class="tex-math">\lambda</span> 取何值时有非零解？并计算此时的 <span class="tex-math">\lambda</span> 及对应的解 <span class="tex-math">u</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于方程 <span class="tex-math tex-display">\begin{cases}
      u'' + \dfrac{\pi^2}{2} u = x &amp; \text{in } U, \\
      u = 0 &amp; \text{on } \partial U.
    \end{cases}</span> 证明：该方程的 <span class="tex-math">H_0^1(U)</span> 弱解 <span class="tex-math">u</span> 存在且唯一，并满足 <span class="tex-math tex-display">\int_0^1 u^2\,\mathrm{d}x \le \frac{4}{3\pi^4}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是有界连通开集，称 <span class="tex-math">u \in H^1(U)</span> 是如下 Neumann 边值问题（20分） <span class="tex-math tex-display">\begin{cases}
    -\Delta u = f &amp; \text{in } U, \\
    \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的弱解，是指对任意 <span class="tex-math">v \in H^1(U)</span> 成立 <span class="tex-math tex-display">\int_U Du \cdot Dv\,\mathrm{d}x = \int_U fv\,\mathrm{d}x.</span> 现设 <span class="tex-math">f \in L^2(U)</span>. 证明：上述方程弱解存在当且仅当 <span class="tex-math">\int_U f\,\mathrm{d}x = 0</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设（20分） <span class="tex-math tex-display">\begin{cases}
    \mathbf{u}_k \rightharpoonup \mathbf{u} &amp; \text{in } L^2(0, T; H_0^1(U)), \\
    \mathbf{u}_k' \rightharpoonup \mathbf{v} &amp; \text{in } L^2(0, T; H^{-1}(U)).
  \end{cases}</span> 证明：<span class="tex-math">\mathbf{u}' = \mathbf{v}</span> in <span class="tex-math">L^2(0, T; H^{-1}(U))</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设具有紧支集的函数 <span class="tex-math">u \in H^1(\mathbb{R}^n) \cap L^6(\mathbb{R}^n)</span> 是半线性方程（15分） <span class="tex-math tex-display">-\Delta u + u^3 = f \quad \text{in } \mathbb{R}^n</span> 的弱解，其中 <span class="tex-math">f \in L^2(\mathbb{R}^n)</span>，证明：<span class="tex-math">u \in H^2(\mathbb{R}^n)</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑热方程：（25分） <span class="tex-math tex-display">\begin{cases}
    \partial_t u - \Delta u = 0 &amp; \text{in } U \times (0, \infty), \\
    u = 0 &amp; \text{on } \partial U \times [0, \infty),
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u_1(x, t), u_2(x, t) \in C_1^2(U \times (0, \infty)) \cap C(\overline{U} \times [0, \infty))</span> 是上述热方程的解，初值分别为 <span class="tex-math tex-display">u_1(x, 0) := g_1(x) \in C^1(\overline{U}), \quad u_2(x, 0) := g_2(x) \in C^1(\overline{U}).</span> 设 <span class="tex-math">g_1(x) \le g_2(x)</span> 对任意 <span class="tex-math">x \in U</span> 成立，证明： <span class="tex-math tex-display">u_1(x, t) \le u_2(x, t) \quad (\forall t \ge 0,\ x \in U).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u(x, t) \in C_1^2(U \times (0, \infty)) \cap C(\overline{U} \times [0, \infty))</span> 是上述热方程的解，初值为 <span class="tex-math">u(x, 0) := u_0(x) \in C^1(\overline{U})</span>. 证明： <span class="tex-math tex-display">\lim_{t \to \infty} \|u(\cdot, t)\|_{L^2(U)} = 0.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 (2) 的条件下，证明：对任意 <span class="tex-math">x \in U</span>，一致地成立： <span class="tex-math tex-display">\lim_{t \to \infty} |u(x, t)| = 0.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
