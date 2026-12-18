---
title: "2020 年秋季学期微分方程 I 期中试卷"
---

# 2020 年秋季学期微分方程 I 期中试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2020-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注意：</strong>计算题只写结果不写过程，不给分。所有题目中使用的定理或者命题需要注明。</p>
<p><strong>请从第1题–第6题中<u>选择五题</u>作答。如果全做，取分数最高的五题计入总分。第7–11题为必答题。</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(13 分) 求微分方程 <span class="tex-math">(1 + xy)y\,dx + (1 - xy)x\,dy = 0</span> 的通解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(13 分) 求微分方程 <span class="tex-math">\dfrac{dy}{dx} = \dfrac{x^4 + y^3}{xy^2}</span> 的通解。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(13 分) 求微分方程 <span class="tex-math">x\left(\dfrac{dy}{dx}\right)^2 - 2y\dfrac{dy}{dx} + 4x = 0</span> 的通解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(13 分) 求微分方程组 <span class="tex-math tex-display">\frac{d\mathbf{y}}{dx} = \begin{pmatrix} 3 &amp; 4 &amp; -10 \\ 2 &amp; 1 &amp; -2 \\ 2 &amp; 2 &amp; -5 \end{pmatrix} \mathbf{y}</span> 的基解矩阵。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(13 分) 已知 <span class="tex-math">y = x</span> 是方程 <span class="tex-math tex-display">y'' + \frac{x}{1 + x^2} y' - \frac{y}{1 + x^2} = 0</span> 的解，求该方程的通解。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(13 分) 用幂级数方法求解微分方程 <span class="tex-math">x^2 y'' + x y' + \left(x^2 - \frac{1}{9}\right)y = 0</span>。（用其它方法求解不给分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(15 分) 考虑微分方程 <span class="tex-math tex-display">\begin{equation}
    y'' + 4y' + 3y = f(x), \tag{1}
\end{equation}</span> 其中 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a, \infty)</span> 上连续，且满足 <span class="tex-math">\lim_{x \to +\infty} f(x) = 0</span>。证明：对方程(1)的任意解 <span class="tex-math">y(x)</span>，均有 <span class="tex-math tex-display">\lim_{x \to +\infty} y(x) = 0.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(15 分) 判断微分方程 <span class="tex-math tex-display">\begin{cases}
      \dot{x} = x - y \\
      \dot{y} = 1 - xy
    \end{cases}</span> 奇点的类型，并画出奇点附近的相图。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>(15 分) 讨论方程组 <span class="tex-math tex-display">\begin{cases}
      \dot{x} = (\epsilon x + 4y)(z + 1) \\
      \dot{y} = (-x + \epsilon y)(z + 1) \\
      \dot{z} = -z^3
    \end{cases}</span> 零解的稳定性，其中 <span class="tex-math">\epsilon \ne 0</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>(20 分) 考虑微分方程 <span class="tex-math tex-display">\begin{equation}
    \frac{dy}{dx} = \cos^2 y + (\lambda + q(x)) \sin^2 y, \quad y(0, \lambda) = y_0 \tag{2}
\end{equation}</span> 其中 <span class="tex-math">q(x)</span> 在 <span class="tex-math">(-\infty, +\infty)</span> 上连续。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明：对于任意的 <span class="tex-math">\lambda \in (-\infty, +\infty)</span>，方程(2)在区间 <span class="tex-math">[0,1]</span> 上存在唯一解 <span class="tex-math">y = \varphi(x, \lambda)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对于任意的 <span class="tex-math">x \in [0,1]</span>，<span class="tex-math">y = \varphi(x, \lambda)</span> 关于 <span class="tex-math">\lambda \in (-\infty, +\infty)</span> 是否连续可微？为什么？</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>令 <span class="tex-math">\omega(\lambda) = \varphi(1, \lambda)</span>。证明：<span class="tex-math">\omega(\lambda)</span> 在区间 <span class="tex-math">-\infty &lt; \lambda &lt; +\infty</span> 上是严格递增的。</p>
</dd>
</dl>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>(20 分) 设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty, +\infty)</span> 上连续且单调递增，证明：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>对于任意给定的常数 <span class="tex-math">C</span>，初值问题 <span class="tex-math tex-display">\begin{equation}
      \frac{dy}{dx} = -f(y) + C, \quad y(x_0) = y_0 \tag{3}
\end{equation}</span> 在 <span class="tex-math">[x_0, +\infty)</span> 上存在解。（提示：为说明 <span class="tex-math">[x_0, +\infty)</span> 是极大右行区间，可以分 <span class="tex-math">C &gt; \sup\{f(x) : -\infty &lt; x &lt; +\infty\}</span>，<span class="tex-math">C &lt; \inf\{f(x) : -\infty &lt; x &lt; +\infty\}</span> 及 <span class="tex-math">\inf\{f(x) : -\infty &lt; x &lt; +\infty\} \le C \le \sup\{f(x) : -\infty &lt; x &lt; +\infty\}</span> 三种情况考虑）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明：在 <span class="tex-math">[x_0, +\infty)</span> 上解是唯一的。</p>
</dd>
</dl>
</dd>
</dl>
</div>
