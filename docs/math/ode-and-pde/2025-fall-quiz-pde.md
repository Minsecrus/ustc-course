---
title: "2025 年秋季学期偏微分方程课堂测验试卷"
---

# 2025 年秋季学期偏微分方程课堂测验试卷

<div class="exam-links">

**试题** / [答案](/math/ode-and-pde/2025-fall-quiz-pde-answers) / [试题+答案](/math/ode-and-pde/2025-fall-quiz-pde-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2025-fall-quiz-pde.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2025-fall-quiz-pde/2025-fall-quiz-pde.tex)

</div>

## 试题 1（20 分）. 填空题，不需要写过程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）设空间维数 <span class="tex-math">d \geqslant 2</span>，<span class="tex-math">u \in C^2(\mathbb{R}^d)</span> 是径向函数，即 <span class="tex-math">u(\bm{x})</span> 的取值仅依赖 <span class="tex-math">r := |\bm{x}|</span>。若令 <span class="tex-math">v(r) = u(|\bm{x}|)</span>，则 <span class="tex-math">\Delta u(\bm{x}) =</span> <span class="blank"></span>（请用含 <span class="tex-math">v(r), v'(r), v''(r)</span> 的式子表示）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）考虑传输方程的初值问题 <span class="tex-math tex-display">x\partial_t u + t\partial_x u = 0 \quad (t &gt; 0,\ x \in \mathbb{R}), \qquad u(0, x) = \mathrm{e}^{-2x^2} \quad (x \in \mathbb{R}).</span> 则特征线的方程为 <span class="blank"></span>。</p>
<p>方程解的表达式为 <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）考虑 Burgers 方程 <span class="tex-math tex-display">u_t + uu_x = 0 \quad (t &gt; 0,\ x \in \mathbb{R}), \qquad u(0, x) = 1958 - 2025x \quad (x \in \mathbb{R}).</span> 则解的爆破时间为 <span class="tex-math">t =</span> <span class="blank"></span>，解在爆破时间之前的表达式为 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（4 分）考虑传输方程 <span class="tex-math tex-display">\partial_t u - 11\partial_x u = 0 \quad (t &gt; 0,\ x &lt; 0), \qquad u(0, x) = 45x + 14 \quad (x \leqslant 0), \qquad u(t, 0) = g(t) \quad (t \geqslant 0).</span> 其中 <span class="tex-math">g \in C^1([0, \infty))</span>。则当 <span class="tex-math">g(0) =</span> <span class="blank"></span>，<span class="tex-math">g'(0) =</span> <span class="blank"></span> 时，方程的解 <span class="tex-math">u \in C^1([0, \infty) \times (-\infty, 0])</span>。</p>
</dd>
</dl>
</div>

## 试题 2（10 分）

<div class="exam-body" v-pre>
<p>用傅立叶变换方法计算如下 Laplace 方程有界解的表达式，其中 <span class="tex-math">\varphi \in \mathscr{S}(\mathbb{R})</span>。 <span class="tex-math tex-display">u_{xx} + u_{yy} = 0 \quad (x \in \mathbb{R},\ y &gt; 0), \qquad u(x, 0) = \varphi(x) \quad (x \in \mathbb{R}).</span></p>
</div>

## 试题 3（20 分）

<div class="exam-body" v-pre>
<p>考虑一根两端固定的弦发生阻尼振动的方程，阻尼系数 <span class="tex-math">d \in (0, 2]</span>。 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} + du_t = 0, &amp; t &gt; 0,\ 0 &lt; x &lt; \pi; \\
u(t, 0) = u(t, \pi) = 0, &amp; t \geqslant 0; \\
u(0, x) = \varphi(x),\quad u_t(0, x) = 0, &amp; 0 \leqslant x \leqslant \pi.
\end{cases}</span> 其中初值 <span class="tex-math">\varphi \in C^3([0, \pi])</span> 满足相容性条件 <span class="tex-math">\varphi(0) = \varphi(\pi) = \varphi''(0) = \varphi''(\pi) = 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（12 分）用分离变量法求出方程解的表达式（用含 <span class="tex-math">\varphi</span> 的式子表示）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（4 分）若 <span class="tex-math">0 &lt; d &lt; 2</span>，证明：存在仅依赖初值 <span class="tex-math">\varphi</span> 的常数 <span class="tex-math">C &gt; 0</span>，使得 <span class="tex-math">(1)</span> 中求得的解满足 <span class="tex-math tex-display">|u(t, x)| \leqslant C\mathrm{e}^{-\frac{d}{2}t}, \quad \forall t &gt; 0,\ x \in (0, \pi).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（4 分）若 <span class="tex-math">d = 2</span>，是否存在不恒为零且满足相容性条件的 <span class="tex-math">\varphi(x)</span>，使得对任意固定的 <span class="tex-math">x \in (0, \pi)</span> 有 <span class="tex-math tex-display">\limsup_{t \to +\infty} \mathrm{e}^t |u(t, x)| = +\infty</span> 成立？若是，请构造一个满足该式的 <span class="tex-math">\varphi(x)</span>，否则请证明这个式子不对。</p>
</dd>
</dl>
</div>
