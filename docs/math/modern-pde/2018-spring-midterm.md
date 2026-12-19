---
title: "2018 年春季学期微分方程 II 期中试卷"
---

# 2018 年春季学期微分方程 II 期中试卷

<div class="exam-links">

[下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2018-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2018-spring-midterm/2018-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述弱导数的定义，并简单描述定义的动机；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是区域，<span class="tex-math">u</span> 在 <span class="tex-math">U</span> 上的经典导数 a.e. 存在，问：<span class="tex-math">u</span> 在 <span class="tex-math">U</span> 上的弱导数是否存在？若是，请证明；若否，举出反例并验证。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述 Sobolev 空间的定义；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">U = B(0, 1/2) \subseteq \mathbb{R}^n</span>，令 <span class="tex-math">u(x) = |\log |x||^a</span>，给出 <span class="tex-math">a, n, p</span> 满足的条件使得 <span class="tex-math">u \in W^{1,p}(U)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>将 <span class="tex-math">U</span> 换成 <span class="tex-math">B(0,2) \setminus B(0, 1/2)</span>，求 <span class="tex-math">a, n</span> 的条件使得 <span class="tex-math">u \in H^1(U)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p &lt; \infty</span>，<span class="tex-math">U</span> 是有界开区域。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in L^1_{\mathrm{loc}}(U)</span> 且弱导数 <span class="tex-math">\nabla u</span> 存在。若 <span class="tex-math">f \in C^1(\mathbb{R})</span> 满足 <span class="tex-math">\sup_{x \in \mathbb{R}} |f'(x)| &lt; \infty</span>，证明复合函数 <span class="tex-math">f \circ u</span> 的弱导数存在并满足 <span class="tex-math">\nabla(f \circ u) = (f' \circ u)\nabla u</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Evans 5.18 题；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">u \in W^{1,p}(U)</span>，则 <span class="tex-math">|u| \in W^{1,p}(U)</span> 并计算其弱导数和 <span class="tex-math">W^{1,p}</span> 范数。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">u \in W^{1,p}(U)</span>，证明对任意常数 <span class="tex-math">c</span> 有 <span class="tex-math">\nabla u = 0</span> a.e. on <span class="tex-math">\{x : u(x) = c\}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p &lt; \infty</span>，<span class="tex-math">U</span> 是有界开区域并且边界 <span class="tex-math">C^1</span>，<span class="tex-math">n \ge 2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述定义：<span class="tex-math">L^p(U)</span> 上的序列弱收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\{u_k\}</span> 是 <span class="tex-math">W^{1,p}</span> 中的有界序列，证明：存在子列 <span class="tex-math">\{u_{k_j}\}</span>，<span class="tex-math">u \in W^{1,p}</span>，使得 <span class="tex-math">u_{k_j} \to u</span> in <span class="tex-math">W^{1,p}</span>；<span class="exam-errata">（勘误：原文写作强收敛箭头 <span class="tex-math">\to</span>，应为弱收敛 <span class="tex-math">u_{k_j} \rightharpoonup u</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\{u_k\}</span> 是 <span class="tex-math">W^{1,p}</span> 中的非负有界序列，且 <span class="tex-math">1 \le p &lt; n</span>。证明存在子列 <span class="tex-math">\{u_{k_j}\}</span>，<span class="tex-math">u \in W^{1,p}</span>，使得 <span class="tex-math tex-display">\int_U u_{k_j}^{p^*-1} v \,\mathrm{d}x \to \int_U u^{p^*-1} v \,\mathrm{d}x.</span> <span class="exam-errata">（勘误：原文未注明 <span class="tex-math">v</span> 的所属空间（通常为任意 <span class="tex-math">v \in L^{p^*}(U)</span>），且本小题 <span class="tex-math">1 \le p &lt; n</span> 与大题条件 <span class="tex-math">1 &lt; p &lt; \infty</span> 边界处不一致（<span class="tex-math">p=1</span> 时 <span class="tex-math">W^{1,1}</span> 不自反））</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p \le q \le \infty</span>，<span class="tex-math">u \in L^p \cap L^q</span>。证明 <span class="tex-math">\|u\|_{L^r} \le \|u\|_{L^p}^a \|u\|_{L^q}^{1-a}</span>，其中 <span class="tex-math">0 \le a \le 1</span>，<span class="tex-math">1/r = a/p + (1-a)/q</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p &lt; n</span>，<span class="tex-math">1 \le q &lt; r &lt; p^*</span>，对某个 <span class="tex-math">a \in (0,1)</span> 和某个常数 <span class="tex-math">C &gt; 0</span> 有 <span class="tex-math tex-display">\|u\|_{L^r(\mathbb{R}^n)} \le c \|u\|_{L^q}^\theta \|\nabla u\|_{L^p}^{1-\theta}, \quad \forall u \in W^{1,p} \cap L^q.</span> <span class="exam-errata">（勘误：原文文字中写作 <span class="tex-math">a \in (0,1)</span>、<span class="tex-math">C &gt; 0</span>，不等式中写作 <span class="tex-math">\theta</span>、<span class="tex-math">c</span>，应为同一对参数）</span></p>
<p>用 scaling 方法求 <span class="tex-math">\theta</span> 并证明这个不等式。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是有界开区域，<span class="tex-math">n \ge 2</span>，<span class="tex-math">2 \le p &lt; \infty</span>。考虑 <span class="tex-math">p</span>-Laplacian 方程： <span class="tex-math tex-display">\begin{cases}
\Delta_p u := \operatorname{div}(|\nabla u|^{p-2}\nabla u) = f(x) &amp; \text{in } U, \\
u(x) = 0 &amp; \text{on } \partial U.
\end{cases}</span> 称 <span class="tex-math">u \in W_0^{1,p}</span> 是该方程的弱解是指：对任意 <span class="tex-math">\phi \in W_0^{1,p}</span> 成立 <span class="tex-math tex-display">\int_U |\nabla u|^{p-2}\nabla u \cdot \nabla \phi = \int_U f \phi \,\mathrm{d}x.</span> <span class="exam-errata">（勘误：由 <span class="tex-math">\Delta_p u = f</span> 分部积分所得弱形式应为 <span class="tex-math">-\int_U |\nabla u|^{p-2}\nabla u \cdot \nabla\phi \,\mathrm{d}x = \int_U f\phi \,\mathrm{d}x</span>（即原方程与弱形式及下方能量泛函差一负号）；且此式左端原文漏写 <span class="tex-math">\,\mathrm{d}x</span>）</span></p>
<p>现已知该问题的能量泛函为 <span class="tex-math tex-display">E[u] = \frac{1}{p}\int_U |\nabla u|^p \,\mathrm{d}x - \int_U fu \,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">u_*</span> 是如上边值问题的弱解，当且仅当 <span class="tex-math">E[u]</span> 在 <span class="tex-math">u_*</span> 处的 Fréchet 导数是 <span class="tex-math">0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：存在常数 <span class="tex-math">u &gt; 0</span> 使得 <span class="tex-math">E[u] \ge -C</span>，<span class="tex-math">\forall u \in W_0^{1,p}</span>；<span class="exam-errata">（勘误：原文此处写作 <span class="tex-math">u &gt; 0</span>，应为 <span class="tex-math">C &gt; 0</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\{u_k\}</span> 是 <span class="tex-math">W_0^{1,p}</span> 中的有界序列，证明：存在子列 <span class="tex-math">\{u_{k_j}\} \in W_0^{1,p}</span>，使得 <span class="tex-math tex-display">E\Bigl[\liminf_j u_{k_j}\Bigr] \le \liminf_j E[u_{k_j}];</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">\{u_{k_j}\} \in W_0^{1,p}</span>，应为 <span class="tex-math">\{u_{k_j}\} \subset W_0^{1,p}</span>；另对一般函数列通常写作弱极限 <span class="tex-math">E[u_*] \le \liminf_j E[u_{k_j}]</span>（取子列几乎处处收敛时二者一致））</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">u_* \in W_0^{1,p}</span> 使得 <span class="tex-math">E[u_*] = \inf_{u \in W_0^{1,p}} E[u]</span>，从而 <span class="tex-math">u_*</span> 为如上边值问题的解。</p>
</dd>
</dl>
</dd>
</dl>
</div>
