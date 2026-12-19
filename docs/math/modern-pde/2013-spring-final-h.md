---
title: "2013 年春季学期微分方程 II（H）期末试卷"
---

# 2013 年春季学期微分方程 II（H）期末试卷

<div class="exam-links">

[下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2013-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2013-spring-final-h/2013-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>注：本试卷共 5 题，总分 100 分。所有题目的解答要有详细过程，其中使用的定理或命题需要注明。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">u</span> 是下述方程的光滑解（25分） <span class="tex-math tex-display">\begin{cases}
\partial_t u - \partial_x^2 u = 0 &amp; x \in (0, 1),\, t &gt; 0 \\
u(0, t) = u(1, t) = 0 &amp; t &gt; 0 \\
u(x, 0) = g(x) \in C^\infty[0, 1].
\end{cases}</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\lim_{t \to \infty} \|u(\cdot, t)\|_{L^2[0,1]} = 0</span>，</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|u(\cdot, t)\|_{L^\infty[0,1]}</span> 关于 <span class="tex-math">t</span> 单调递减，</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\lim_{t \to \infty} \|u(\cdot, t)\|_{L^\infty[0,1]} = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">u^i</span>（<span class="tex-math">i = 1, 2</span>）分别是如下方程初值 <span class="tex-math">g</span> 取成 <span class="tex-math">g^i \in C^\infty[0, 1]</span> 时对应的光滑解（25分） <span class="tex-math tex-display">\begin{cases}
\partial_t u - \partial_x^2 u = u(1 - u) &amp; x \in (0, 1),\, t &gt; 0 \\
\partial_x u(0, t) = \partial_x u(1, t) = 0 &amp; t &gt; 0 \\
u(x, 0) = g(x) \in C^\infty[0, 1].
\end{cases}</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若对任意 <span class="tex-math">x \in [0, 1]</span> 有 <span class="tex-math">g^1(x) - g^2(x) \leqslant 0</span>，则 <span class="tex-math">\forall (x, t) \in (0, 1) \times (0, \infty)</span> 有 <span class="tex-math">u^1(x, t) &lt; u^2(x, t)</span>。<span class="exam-errata">（勘误：若 <span class="tex-math">g^1 \equiv g^2</span> 则 <span class="tex-math">u^1 \equiv u^2</span>；严格不等式需补充 <span class="tex-math">g^1 \not\equiv g^2</span>（或将结论改为 <span class="tex-math">u^1(x, t) \leqslant u^2(x, t)</span>））</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">g(x)</span> 恒大于 <span class="tex-math">0</span>，则 <span class="tex-math">\lim_{t \to \infty} u(x, t) = 1</span> 对 <span class="tex-math">x \in [0, 1]</span> 一致成立。（提示：先考虑不含空间变量的解）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">g(x)</span> 为非负函数，且存在 <span class="tex-math">x_0 \in (0, 1)</span> 使得 <span class="tex-math">g(x_0) &gt; 0</span>，则 <span class="tex-math">\lim_{t \to \infty} u(x, t) = 1</span> 对 <span class="tex-math">x \in [0, 1]</span> 一致成立。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^2(U)</span>，其中 <span class="tex-math">U</span> 为 <span class="tex-math">\mathbb{R}^n</span> 中边界光滑的有界开集，<span class="tex-math">\{w_k\}</span> 为 <span class="tex-math">L^2(U)</span> 和 <span class="tex-math">H_0^1(U)</span> 的标准正交集<span class="exam-errata">（勘误：原文写为“标准正交集”；要推出弱解存在通常需 <span class="tex-math">\{w_k\}</span> 为 <span class="tex-math">L^2(U)</span> 的标准正交基且为 <span class="tex-math">H_0^1(U)</span> 的正交基）</span>。设 <span class="tex-math">u_m = \sum_{k=1}^m a_m^k w_k</span> 为积分方程（20分） <span class="tex-math tex-display">\int_U Du_m \cdot Dw_k \,\mathrm{d}x = \int_U f \cdot w_k \,\mathrm{d}x, \qquad k = 1, 2, \cdots, m</span> 的解。证明：存在 <span class="tex-math">\{u_m\}</span> 的子列在 <span class="tex-math">H_0^1(U)</span> 中弱收敛，其弱极限 <span class="tex-math">u</span> 是如下方程的弱解： <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">c &gt; 0</span>，求解如下波方程的初边值问题：（10分） <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u - c^2 \partial_x^2 u = \cos(\pi x)\sin(\omega t) &amp; x \in (0, 1),\, t &gt; 0 \\
\partial_x u(0, t) = \partial_x u(1, t) = 0 &amp; t &gt; 0 \\
u(x, 0) = 0,\ \partial_t u(x) = 0.
\end{cases}</span> <span class="exam-errata">（勘误：原文初值条件漏写 <span class="tex-math">t = 0</span>，应为 <span class="tex-math">\partial_t u(x, 0) = 0</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{D}</span> 为二维欧氏空间中的单位开圆盘，<span class="tex-math">u \in H^2(\mathbb{D}) \cap C(\overline{\mathbb{D}})</span> 满足 <span class="tex-math">\Delta u \leqslant 0</span> a.e. in <span class="tex-math">\mathbb{D}</span>。证明：<span class="tex-math">u(x) \geqslant 0</span> in <span class="tex-math">\mathbb{D}</span>。（20分）</p>
<p><span class="exam-errata">（勘误：原文疑漏边值条件（如 <span class="tex-math">u \geqslant 0</span> on <span class="tex-math">\partial\mathbb{D}</span>；否则 <span class="tex-math">u \equiv -1</span> 即为反例））</span></p>
</dd>
</dl>
</div>
