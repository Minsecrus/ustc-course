---
title: "2019 年春季学期微分方程 II（H）期末试卷"
---

# 2019 年春季学期微分方程 II（H）期末试卷

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2019-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2019-spring-final-h/2019-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>注：每题 20 分，总分 100 分。前四题选做三题。若都做，则取三道分最高的计算成绩。最后两题是必做题。所有题目的解答要有详细过程，其中使用的定理或命题需要注明。</p>
<p>除特别说明以外，本试卷中的 <span class="tex-math">U</span> 均是指 <span class="tex-math">\mathbb{R}^n</span> 中的有界开集，并且边界光滑。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>令 <span class="tex-math">Lu = -\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u)</span>，其中 <span class="tex-math">a^{ij} \in C^\infty(\bar{U})</span> 满足一致椭圆条件且 <span class="tex-math">a^{ij} = a^{ji}</span>。设 <span class="tex-math">\lambda_1</span> 是 <span class="tex-math">L</span> 的主特征值。证明： <span class="tex-math tex-display">\lambda_1 = \min\bigl\{B[u,u] : u \in H_0^1(U),\ \|u\|_{L^2} = 1\bigr\},</span> 其中 <span class="tex-math">B[\cdot,\cdot]</span> 是与 <span class="tex-math">L</span> 对应的双线性型。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> 满足 <span class="tex-math tex-display">\int_U \nabla u_m \cdot \nabla w_k \,\mathrm{d}x = \int_U f w_k \,\mathrm{d}x \quad \forall k = 1, 2, \dots, m.</span> 这里 <span class="tex-math">\{w_k\}</span> 是 <span class="tex-math">H_0^1(U)</span> 的一组标准正交基。证明：序列 <span class="tex-math">\{u_m\}</span> 存在子列，在 <span class="tex-math">H_0^1(U)</span> 意义下弱收敛到如下方程的弱解 <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑热方程 <span class="tex-math tex-display">\begin{cases}
\partial_t u - \Delta u + c(t,x)u = f &amp; \text{in } [0,\infty) \times \mathbb{R}^n, \\
u = g &amp; \text{on } \{t=0\} \times \mathbb{R}^n,
\end{cases}</span> 其中 <span class="tex-math tex-display">\sup_{\mathbb{R}^n \times [0,\infty)} \bigl(|c|, |\partial_{t,x} c|, |\partial_{t,x}^2 c|\bigr) &lt; \infty.</span> 这里 <span class="tex-math">u : [0,T) \times \mathbb{R}^n \to \mathbb{R}</span> 是未知函数。</p>
<p>请用不动点方法证明，对任意 <span class="tex-math">T &gt; 0</span>，该方程存在解 <span class="tex-math">u \in L^2([0,T]; H^1(\mathbb{R}^n))</span>。 <span class="exam-errata">（勘误：原文未明写 <span class="tex-math">f, g</span> 的正则性或可积性条件）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>令 <span class="tex-math">Lu = -\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u) + cu</span>，其中 <span class="tex-math">a^{ij} \in C^\infty(\bar{U})</span> 满足一致椭圆条件且 <span class="tex-math">a^{ij} = a^{ji}</span>，<span class="tex-math">c \ge 0</span>。考虑双曲方程 <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u + Lu = 0 &amp; \text{in } U_T, \\
u = 0 &amp; \text{on } [0,T] \times \partial U, \\
u = f,\ \partial_t u = g &amp; \text{on } \{t=0\} \times U.
\end{cases}</span> 用半群方法证明解的存在性。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">u</span> 是如下 Klein-Gordon 方程的光滑解： <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u - \Delta u + \partial_t u = 0 &amp; \text{in } [0,\infty) \times U, \\
u = 0 &amp; \text{on } [0,\infty) \times \partial U, \\
u = f,\ \partial_t u = g &amp; \text{on } \{t=0\} \times U.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>定义能量 <span class="tex-math tex-display">E(t) = \int |\partial_t u|^2 + |\nabla u|^2 \,\mathrm{d}x,</span> 证明 <span class="tex-math">E'(t) \le 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：存在常数 <span class="tex-math">C &gt; 0</span>，使得对任意 <span class="tex-math">t \ge 0</span>，成立 <span class="tex-math">\|u(t)\|_{L^2(U)} \le C</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 连通且满足内球条件，令 <span class="tex-math tex-display">Lu = -\sum_{i,j=1}^n a^{ij}(x)\partial_i\partial_j u + \sum_{i=1}^n b^i(x)\partial_i u + c(x)u,</span> 其中 <span class="tex-math">a^{ij} \in C^\infty(\bar{U})</span> 满足一致椭圆条件且 <span class="tex-math">c \ge 0</span>。在边界 <span class="tex-math">\partial U</span> 上假设有 <span class="tex-math">\alpha(x) \ge 0</span>。</p>
<p>现设 <span class="tex-math">u \in C^2(U) \cap C(\bar{U})</span> 是如下边值问题的解： <span class="tex-math tex-display">\begin{cases}
Lu = 0 &amp; \text{in } U, \\
\dfrac{\partial u}{\partial n} + \alpha(x)u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">c(x)</span> 在 <span class="tex-math">U</span> 内部不恒为零，或者 <span class="tex-math">\alpha(x)</span> 在边界上不恒为零，则必有 <span class="tex-math">u = 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">c(x)</span> 在 <span class="tex-math">U</span> 内部恒为零，且 <span class="tex-math">\alpha(x)</span> 在边界上恒为零，则必有 <span class="tex-math">u</span> 是常数。</p>
</dd>
</dl>
</dd>
</dl>
</div>
