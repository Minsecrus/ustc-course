---
title: "2026 年秋季学期常微分方程课堂测验试卷（9 月 28 日）"
---

# 2026 年秋季学期常微分方程课堂测验试卷（9 月 28 日）

<div class="exam-links">

**试题** / [答案](/math/ode-and-pde/2026-fall-quiz-ode-0928-answers) / [试题+答案](/math/ode-and-pde/2026-fall-quiz-ode-0928-with-answers) · [下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2026-fall-quiz-ode-0928.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2026-fall-quiz-ode-0928/2026-fall-quiz-ode-0928.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算题（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）证明：方程 <span class="tex-math">x'(t) = x(t)^{1/5},\, x(0) = 0</span> 在 <span class="tex-math">\mathbb{R}</span> 上有无穷多个 <span class="tex-math">C^1</span> 的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）求解 <span class="tex-math">x'(t) = -x^2(t) - \dfrac{1}{4t^2},\, x(1) = 0,\, t &gt; 0</span>，并写出极大存在区间。</p>
<p>提示：先找特解 <span class="tex-math">x_p(t) = C/t</span>，然后令 <span class="tex-math">x(t) = x_p(t) + \dfrac{1}{y(t)}</span> 去求解 <span class="tex-math">y(t)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解一阶线性方程组的初值问题（12分） <span class="tex-math tex-display">\frac{\,\mathrm{d}\bm{x}}{\,\mathrm{d}t} =
\begin{bmatrix}
1 &amp; -1 &amp; 4 \\
5 &amp; -1 &amp; 0 \\
4 &amp; 0 &amp; 0
\end{bmatrix}
\bm{x}, \qquad
\bm{x}(0) =
\begin{bmatrix}
2 \\
3 \\
3
\end{bmatrix}.</span> 本题特征值、特征向量的数字较简单。如果你算出带根号或者有虚特征值，那肯定算错了。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">b \in \mathbb{R}</span> 为给定的常数。对任意 <span class="tex-math">a, \lambda \in \mathbb{R}</span>，考虑含参初值问题（18分） <span class="tex-math tex-display">x'(t) = t^3 - x(t)^3 + \lambda \qquad (t \geqslant 0), \qquad x(0) = a.</span> 将其极大解记作 <span class="tex-math">x(t) = \varphi(t; a, \lambda)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（8 分）证明：对任意 <span class="tex-math">a, \lambda \in \mathbb{R}</span>，如上初值问题的解在 <span class="tex-math">t \in [0, +\infty)</span> 是整体存在的；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）对任意固定的 <span class="tex-math">a \in \mathbb{R}</span>，证明：至多存在一个 <span class="tex-math">\lambda \in \mathbb{R}</span> 使得 <span class="tex-math">\varphi(1; a, \lambda) = b</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">I \subset \mathbb{R}</span> 为非空区间，函数 <span class="tex-math">\Lambda \in C^1(I)</span> 满足 <span class="tex-math">\varphi(1; a, \Lambda(a)) = b</span> 对任意的 <span class="tex-math">a \in I</span> 成立，证明：<span class="tex-math">\Lambda</span> 在 <span class="tex-math">I</span> 上严格单调递减。</p>
</dd>
</dl>
<p>提示：(2) 中 <span class="tex-math">\dfrac{\partial \varphi}{\partial \lambda}(t; a, \lambda)</span> 满足的变分方程是什么？</p>
</dd>
</dl>
</div>
