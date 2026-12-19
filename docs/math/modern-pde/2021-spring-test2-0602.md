---
title: "2021 年春季学期微分方程 II 第二次阶段测验试卷（6 月 2 日）"
---

# 2021 年春季学期微分方程 II 第二次阶段测验试卷（6 月 2 日）

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-test2-0602.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-test2-0602/2021-spring-test2-0602.tex)

</div>

<div class="exam-body" v-pre>
<p>除特别说明外，试卷中的 <span class="tex-math">U</span> 均为 <span class="tex-math">\mathbb{R}^n</span> 中的有界开集，<span class="tex-math">\partial U \in C^\infty</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f \in L^2(U)</span>。试给出如下边值问题弱解 <span class="tex-math">u \in H^1(U)</span> 的定义，并证明弱解的存在性和唯一性。 <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U \\
u + 2\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">U = (0, 2\pi) \times (0, 2\pi)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + \lambda u = 0 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 在 <span class="tex-math">\lambda</span> 取何值时有非零解？计算此时的 <span class="tex-math">\lambda</span> 及对应的解 <span class="tex-math">u</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）证明：方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + \dfrac{5}{4} u = ax + by + c &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 存在弱解 <span class="tex-math">u \in H_0^1(U)</span> 的充分必要条件是 <span class="tex-math">a = b = 0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（8 分）用 Lax-Milgram 定理证明 <span class="tex-math tex-display">\begin{cases}
\Delta u + \dfrac{1}{4} u = x^2 + y^2 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 存在唯一弱解 <span class="tex-math">u \in H_0^1(U)</span>，并证明 <span class="tex-math">\displaystyle\int_U u^2 \,\mathrm{d}x \le \frac{128\pi^2}{3}</span>。<span class="exam-errata">（勘误：原文右端为 <span class="tex-math">\frac{128\pi^2}{3}</span>，经第一特征模态投影估算 <span class="tex-math">\int_U u^2 \,\mathrm{d}x &gt; \frac{128\pi^2}{3}</span>，原题常数疑有误）</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">u \in C^2(U)</span> 为方程 <span class="tex-math tex-display">Lu = \sum_{i,j=1}^n a^{ij} u_{x_i x_j} + \sum_{i=1}^n b^i u_{x_i} = 0 \quad \text{in } U</span> 的解，且 <span class="tex-math">u &gt; 0</span>，<span class="tex-math">L</span> 的系数满足 <span class="tex-math">a^{ij} = a^{ji}</span>，<span class="tex-math">a^{ij}, b^i \in C^1(U)</span>（<span class="tex-math">i,j = 1,\dots,n</span>），存在常数 <span class="tex-math">\lambda &gt; 0</span>，<span class="tex-math">\Lambda &gt; 0</span> 使得对于几乎处处的 <span class="tex-math">x \in U</span>，<span class="tex-math">\xi \in \mathbb{R}^n</span>，<span class="tex-math">\lambda |\xi|^2 \le \sum_{i,j=1}^n a^{ij}(x)\xi_i \xi_j \le \Lambda |\xi|^2</span>。证明：对于任意 <span class="tex-math">V \subset\subset U</span>，存在 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math tex-display">\sup_V u \le C \inf_V u,</span> 其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">V</span> 和 <span class="tex-math">L</span> 的系数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">u \in H_0^1(U)</span> 为边值问题 <span class="tex-math tex-display">\begin{cases}
Lu = -\displaystyle\sum_{i,j=1}^n \left(a^{ij} u_{x_i}\right)_{x_j} = f &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 的弱解，<span class="tex-math">L</span> 的系数满足 <span class="tex-math">a^{ij} = a^{ji}</span>，<span class="tex-math">a^{ij} \in C^1(\bar{U})</span>（<span class="tex-math">i,j = 1,\dots,n</span>），存在常数 <span class="tex-math">\lambda &gt; 0</span>，<span class="tex-math">\Lambda &gt; 0</span> 使得对于几乎处处的 <span class="tex-math">x \in U</span>，<span class="tex-math">\xi \in \mathbb{R}^n</span>，<span class="tex-math">\lambda |\xi|^2 \le \sum_{i,j=1}^n a^{ij}(x)\xi_i \xi_j \le \Lambda |\xi|^2</span>，<span class="tex-math">f \in L^2(U)</span>。证明：<span class="tex-math">u \in H^2(U)</span>，且成立 <span class="tex-math tex-display">\|u\|_{H^2(U)} \le C\left(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}\right),</span> 其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">U</span> 和 <span class="tex-math">L</span> 的系数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f \in L^2(U)</span>。对于 <span class="tex-math">\varepsilon&gt; 0</span>，记 <span class="tex-math">u_\varepsilon\in H_0^1(U)</span> 为方程 <span class="tex-math tex-display">-\varepsilon\Delta u_\varepsilon+ u_\varepsilon= f \quad \text{in } U</span> 的弱解。证明：<span class="tex-math">u_\varepsilon\to f</span> in <span class="tex-math">L^2(U)</span>。</p>
</dd>
</dl>
</div>
