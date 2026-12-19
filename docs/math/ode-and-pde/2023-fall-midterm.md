---
title: "2023 年秋季学期微分方程引论期中试卷"
---

# 2023 年秋季学期微分方程引论期中试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2023-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>（1）从第 1–4 题中选择三个题进行作答. 如果全做，得分最高的三个题计入总分.（2）计算题只写结果不写过程，不给分.（3）所有题目中使用的定理或者命题需要注明.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求微分方程 <span class="tex-math">y'' - 2y' + 2y = \mathrm{e}^x \sin x</span> 的通解.（15分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求微分方程组（15分） <span class="tex-math tex-display">\frac{\,\mathrm{d}\mathbf{y}}{\,\mathrm{d}x} = \begin{pmatrix}
3 &amp; -1 &amp; -1 \\
1 &amp; 1 &amp; -1 \\
1 &amp; -1 &amp; 1
\end{pmatrix} \mathbf{y}</span> 的通解.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分别作出 <span class="tex-math">\mu = 1</span> 和 <span class="tex-math">\mu = 3</span> 微分方程组（15分） <span class="tex-math tex-display">\begin{cases}
\dot{x} = y \\
\dot{y} = -x - \mu(x^2 - 1)y
\end{cases}</span> 奇点 <span class="tex-math">(0, 0)</span> 附近的相图.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>利用（广义）幂级数方法求解微分方程（15分） <span class="tex-math tex-display">2xy'' + y' + xy = 0.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>令 <span class="tex-math">\theta(x, \lambda)</span> 是方程（15分） <span class="tex-math tex-display">\theta'(x, \lambda) = \cos\theta(x, \lambda) + \lambda(1 + x^2)\sin^2\theta(x, \lambda), \quad x \in [0, 1]</span> 满足初始条件 <span class="tex-math">\theta(0, \lambda) = \lambda</span> 的解.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：对于任意的 <span class="tex-math">\lambda \in \mathbb{R}</span>，<span class="tex-math">\theta(x, \lambda)</span> 在 <span class="tex-math">[0, 1]</span> 上存在且唯一.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明：<span class="tex-math">\theta(x, \lambda)</span> 关于 <span class="tex-math">x \in [0, 1], \lambda \in \mathbb{R}</span> 是连续可微的.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明：对于任意固定的 <span class="tex-math">x \in (0, 1]</span>，函数 <span class="tex-math">\theta(x, \lambda)</span> 关于 <span class="tex-math">\lambda \in \mathbb{R}</span> 是严格单调递增的.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设初值问题 <span class="tex-math tex-display">\begin{cases}
y' = \sin^2 x + (y + 1)^2 \\
y(0) = 0
\end{cases}</span> 的解向右侧可延伸的最大存在区间为 <span class="tex-math">[0, \beta)</span>. 证明： <span class="tex-math tex-display">\frac{\pi}{4} \le \beta \le 1.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>考虑方程组（15分） <span class="tex-math tex-display">\begin{equation}
\frac{\,\mathrm{d}x}{\,\mathrm{d}t} = Ax + R(t, x), \tag{1}
\end{equation}</span> 其中 <span class="tex-math">A</span> 是常数矩阵，<span class="tex-math">R(t, x)</span> 在 <span class="tex-math">\{(t, x) : t \ge t_0,\ \|x\| \le h\}</span> 上连续，且 <span class="tex-math tex-display">\|R(t, x)\| \le \alpha(t)\|x\|,</span> 其中 <span class="tex-math">\alpha(t)</span> 是 <span class="tex-math">t \ge t_0</span> 上的非负连续函数，且 <span class="tex-math">\int_{t_0}^{\infty} \alpha(t)\,\mathrm{d}t &lt; +\infty</span>. 证明：如果方程组 <span class="tex-math">\frac{\,\mathrm{d}x}{\,\mathrm{d}t} = Ax</span> 的一切解都是有界的，那么方程组 <span class="tex-math">(1)</span> 的零解是 Lyapunov 正向稳定的.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>考虑方程（15分） <span class="tex-math tex-display">y'' + f(x)y = 0,</span> 其中 <span class="tex-math">f \in C(\mathbb{R})</span> 满足 <span class="tex-math tex-display">\int_{\mathbb{R}} |f(x)|\,\mathrm{d}x + \int_1^\infty x|f(x)|\,\mathrm{d}x &lt; \infty.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明存在至少一个解 <span class="tex-math">\varphi(x)</span> 使得 <span class="tex-math tex-display">\lim_{x \to +\infty} \varphi(x) = 1, \qquad \lim_{x \to +\infty} \varphi'(x) = 0.</span> 提示：把 <span class="tex-math">x = +\infty</span> 作为初值，向后演化，把问题转化为积分方程（需要证明） <span class="tex-math tex-display">\varphi(x) = 1 + \int_x^\infty (x - s)f(s)\varphi(s)\,\mathrm{d}s.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明存在至少一个解 <span class="tex-math">\psi(x)</span> 使得 <span class="tex-math tex-display">\lim_{x \to +\infty} \frac{\psi(x)}{x} = 1, \qquad \lim_{x \to +\infty} \psi'(x) = 1.</span> 提示：可以使用 (a) 的结论，即使你无法证明；也可以不使用.</p>
</dd>
</dl>
</dd>
</dl>
</div>
