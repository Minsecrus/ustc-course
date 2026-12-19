---
title: "2024 年秋季学期微分方程引论期中试卷"
---

# 2024 年秋季学期微分方程引论期中试卷

<div class="exam-links">

**试题** / [答案](/math/ode-and-pde/2024-fall-midterm-answers) / [试题+答案](/math/ode-and-pde/2024-fall-midterm-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注意：计算题只写结果不写过程，不给分。所有题目中使用的定理或者命题需要注明。</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）求微分方程 <span class="tex-math">\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = -\dfrac{y}{1+x} + y^2</span> 的通解。这个方程的零解是稳定的吗？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）求线性方程组 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = y + \cos t, \\[8pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = -x + 1
\end{cases}</span> 的通解。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）求微分方程 <span class="tex-math">x^2 y'' - 2xy' + 2y = x\ln x</span> 的通解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（15分）做出方程组 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = 2y + xy, \\[8pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = x + y
\end{cases}</span> 的平衡点附近的相图。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（5分）用零斜线法做出上述方程组在全平面的相图。（提示：有可能比较耗时，可以留到最后做）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）讨论方程组 <span class="tex-math tex-display">\begin{cases}
x' = (\epsilon x + 2y)(z+1), \\[2pt]
y' = (-x + \epsilon y)(z+1), \\[2pt]
z' = -z^5
\end{cases}</span> 的零解的稳定性。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = A(t)x</span>。如果 <span class="tex-math">A(t)</span> 在 <span class="tex-math">[0, \infty)</span> 上连续且 <span class="tex-math">\displaystyle\int_0^\infty \operatorname{tr}(A(s))\,\mathrm{d}s = +\infty</span>，证明：该方程组至少有一个解在 <span class="tex-math">[0, \infty)</span> 上无界。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\theta(x)</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
\theta'(x) = \dfrac{1}{2} + x^2 - 2x\sin^2\theta(x), \quad x \in [0, 1], \\[6pt]
\theta(0) = 1.
\end{cases}</span> 证明：对于任意的 <span class="tex-math">x \in [0, 1]</span>，<span class="tex-math">\theta(x) &gt; 0</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f(x, y)</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的连续函数，并且对 <span class="tex-math">y</span> 满足李普希兹条件，即存在 <span class="tex-math">L &gt; 0</span> 使得对于任意的 <span class="tex-math">y_1, y_2 \in \mathbb{R}</span>， <span class="tex-math tex-display">|f(x, y_1) - f(x, y_2)| \le L|y_1 - y_2|.</span> 证明：初值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = f(x, y)\sin(2x), \\[8pt]
y(0) = 0
\end{cases}</span> 的解 <span class="tex-math">y(x)</span> 在 <span class="tex-math">(-\infty, +\infty)</span> 上存在。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>令 <span class="tex-math">f(t, x, y)</span> 在 <span class="tex-math">[0, 1] \times \mathbb{R}\times \mathbb{R}</span> 上连续可微。已知 <span class="tex-math">\varphi(t)</span> 是二阶微分方程 <span class="tex-math tex-display">\begin{equation*}
x'' = f(t, x, x') \tag{E}
\end{equation*}</span> 在 <span class="tex-math">[0, 1]</span> 上的解，<span class="tex-math">\varphi(0) = a</span>，<span class="tex-math">\varphi(1) = b</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（5分）设 <span class="tex-math">\varphi'(0) = \alpha_0</span>，证明：如果 <span class="tex-math">|\alpha - \alpha_0|</span> 充分小，令 <span class="tex-math">\theta</span>（看作是 <span class="tex-math">t, \alpha</span> 的函数）是以 <span class="tex-math">\theta(0, \alpha) = a</span>，<span class="tex-math">\theta'(0, \alpha) = \alpha</span> 为初值的 (E) 的解，那么 <span class="tex-math">\theta(t, \alpha)</span> 在 <span class="tex-math">[0, 1]</span> 上存在。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（10分）定义 <span class="tex-math">u(t) = \dfrac{\partial \theta}{\partial \alpha}(t, \alpha_0)</span>，求 <span class="tex-math">u</span> 所满足的微分方程及初值 <span class="tex-math">u(0), u'(0)</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>（10分）假设对于所有的 <span class="tex-math">t \in [0, 1]</span> 及 <span class="tex-math">(x, y) \in \mathbb{R}^2</span>，<span class="tex-math">\dfrac{\partial f}{\partial x} &gt; 0</span>。证明：<span class="tex-math">u' \ge 0</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>（5分）证明：如果 <span class="tex-math">|\beta - b|</span> 充分小，那么存在 <span class="tex-math">x'' = f(t, x, x')</span> 的解 <span class="tex-math">\psi</span>，使得 <span class="tex-math">\psi(0) = \alpha</span>，<span class="tex-math">\psi(1) = \beta</span>。（提示：只要证明给定 <span class="tex-math">\beta</span>，可以用隐函数定理说明由 <span class="tex-math">\theta(1, a) = \beta</span> 可解出 <span class="tex-math">a = a(\beta)</span>。）<span class="exam-errata">（勘误：原卷此问中 <span class="tex-math">a</span> 与 <span class="tex-math">\alpha</span> 对调，应为 <span class="tex-math">\psi(0) = a</span>、<span class="tex-math">\theta(1, \alpha) = \beta</span>、<span class="tex-math">\alpha = \alpha(\beta)</span>）</span></p>
<p>（提醒：每一小问都可以用前面题目的结论，即使你无法证明。注意区分 <span class="tex-math">a</span> 与 <span class="tex-math">\alpha</span>）</p>
</dd>
</dl>
</dd>
</dl>
</div>
