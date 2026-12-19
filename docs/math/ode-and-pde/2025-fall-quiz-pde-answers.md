---
title: "2025 年秋季学期偏微分方程课堂测验试卷参考解答"
---

# 2025 年秋季学期偏微分方程课堂测验试卷参考解答

<div class="exam-links">

[试题](/math/ode-and-pde/2025-fall-quiz-pde) / **答案** / [试题+答案](/math/ode-and-pde/2025-fall-quiz-pde-with-answers) · [下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2025-fall-quiz-pde-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2025-fall-quiz-pde/2025-fall-quiz-pde.tex)

</div>

## 试题 1（20 分）. 填空题，不需要写过程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">v''(r) + \frac{d - 1}{r}v'(r).</span> <strong>评分标准：</strong>本题 5 分，其它答案不得分。课堂上两次提到过，本题做不出来要打屁股。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>特征线的方程为 <span class="tex-math">x^2 = t^2 + C\ (C \in \mathbb{R})</span>。</p>
<p>方程解的表达式为 <span class="tex-math tex-display">u(t, x) = \begin{cases}
\mathrm{e}^{-2(x^2 - t^2)}, &amp; |x| \geqslant t, \\[4pt]
F(x^2 - t^2)\ \text{其中 } F \in C^1(\mathbb{R}), &amp; |x| &lt; t.
\end{cases}</span> <span class="exam-note">（注：若要求 <span class="tex-math">u \in C^1</span> 跨越 <span class="tex-math">|x| = t</span>，还需相容条件 <span class="tex-math">F(0) = 1</span>、<span class="tex-math">F'(0) = -2</span>）</span></p>
<p><strong>评分标准：</strong>第一空 2 分，第二空 4 分，<span class="tex-math">|x| \geqslant t</span> 和 <span class="tex-math">|x| &lt; t</span> 情况各 2 分。本题为习题 1.1.2 改数字。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>解的爆破时间为 <span class="tex-math">t = \dfrac{1}{2025}</span>，解在爆破时间之前的表达式为 <span class="tex-math tex-display">u(t, x) = \frac{1958 - 2025x}{1 - 2025t}.</span> <strong>评分标准：</strong>第一空 2 分，第二空 3 分。本题为 1.1 节的 Burgers 方程，其中得到 <span class="tex-math">u = \varphi(x - ut)</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">g(0) = 14</span>，<span class="tex-math">g'(0) = 495</span>。</p>
<p><strong>评分标准：</strong>每空 2 分，共 4 分。本题为 1.2 节传输方程边值问题中的初值相容性条件的结论。</p>
</dd>
</dl>
</div>

## 试题 2（10 分）

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">x</span> 变量作傅立叶变换可得到关于 <span class="tex-math">y</span> 变量的常微分方程 <span class="tex-math tex-display">-\xi^2\hat{u}(\xi, y) + \hat{u}_{yy}(\xi, y) = 0, \qquad \hat{u}(\xi, 0) = \hat{\varphi}(\xi), \qquad \xi \in \mathbb{R},\ y &gt; 0.</span> 该常微分方程的通解为 <span class="tex-math tex-display">\hat{u}(\xi, y) = C_1(\xi)\mathrm{e}^{-|\xi|y} + C_2(\xi)\mathrm{e}^{|\xi|y}.</span> 因为我们要求方程的解有界，所以应该去掉指数增长的部分 <span class="tex-math">\mathrm{e}^{|\xi|y}</span>（否则其傅立叶逆变换的积分不收敛），因此代入初值得到 <span class="tex-math">\hat{u}(\xi, y) = \mathrm{e}^{-|\xi|y}\hat{\varphi}(\xi)\ (y &gt; 0)</span>。</p>
<p>令 <span class="tex-math">F_y(\xi) := \mathrm{e}^{-|\xi|y}</span>，计算它的傅立叶逆变换如下： <span class="tex-math tex-display">\begin{align*}
\check{F}_y(x) &amp;= \frac{1}{\sqrt{2\pi}}\int_{\mathbb{R}} \mathrm{e}^{\mathrm{i}x\xi - |\xi|y}\,\mathrm{d}\xi \\
&amp;= \frac{1}{\sqrt{2\pi}}\left(\int_{-\infty}^0 \mathrm{e}^{(\mathrm{i}x + y)\xi}\,\mathrm{d}\xi + \int_0^{+\infty} \mathrm{e}^{(\mathrm{i}x - y)\xi}\,\mathrm{d}\xi\right) \\
&amp;= \frac{1}{\sqrt{2\pi}}\left(\frac{1}{\mathrm{i}x + y} - \frac{1}{\mathrm{i}x - y}\right) = \sqrt{\frac{2}{\pi}}\,\frac{y}{x^2 + y^2}.
\end{align*}</span> 最后，利用傅立叶变换的性质（卷积 <span class="tex-math">\leftrightarrow</span> 乘积）可得 <span class="tex-math tex-display">u(x, y) = \bigl(\hat{u}(\cdot, y)\bigr)^{\vee}(x) = \frac{1}{\sqrt{2\pi}}(\check{F}_y * \varphi)(x) = \frac{1}{\pi}\int_{\mathbb{R}} \frac{y}{(x - z)^2 + y^2}\varphi(z)\,\mathrm{d}z.</span></p>
<p><strong>评分标准：</strong>满分 10 分，本题是习题 2.4.2 的原题。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对 <span class="tex-math">x</span> 变量作傅立叶变换得到正确的常微分方程，得 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>正确求解 <span class="tex-math">\hat{u}(\xi, y)</span> 常微分方程，得 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>正确计算 <span class="tex-math">F_y(\xi)</span> 的傅立叶逆变换，得 4 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算出 <span class="tex-math">u</span> 的表达式，得 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算 <span class="tex-math">\hat{u}</span> 和 <span class="tex-math">\check{F}_y(\cdot)</span> 时，<span class="tex-math">|\xi|</span> 漏掉绝对值的，得一半分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>傅立叶逆变换中系数 <span class="tex-math">\sqrt{2/\pi}</span> 算错、最后一步乘积变卷积写错系数 <span class="tex-math">1/\sqrt{2\pi}</span> 的，各扣 1 分。</p>
</dd>
</dl>
</div>

## 试题 3（20 分）

<div class="exam-body" v-pre>
<p><strong>证明：</strong>(1) 将具有变量分离形式的解 <span class="tex-math">u(t, x) = T(t)X(x)</span> 代入阻尼波方程，得到 <span class="tex-math tex-display">T''(t)X(x) - T(t)X''(x) + dT'(t)X(x) = 0 \implies \frac{T''(t) + dT'(t)}{T(t)} = \frac{X''(x)}{X(x)} = -\lambda\ (\text{常数}).</span> 现在求解 <span class="tex-math">X</span> 满足的常微分方程得到 <span class="tex-math tex-display">-X''(x) = \lambda X(x)\ (0 &lt; x &lt; \pi),\quad X(0) = X(\pi) = 0 \implies \lambda_n = n^2,\quad X_n(x) = \sin nx.</span> 将该特征值代入 <span class="tex-math">T</span> 的方程，得到 <span class="tex-math tex-display">T_n''(t) + dT_n'(t) + n^2 T_n(t) = 0.</span> 其特征方程为 <span class="tex-math">r_n^2 + dr_n + n^2 = 0</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">0 &lt; d &lt; 2</span>，则特征方程的判别式 <span class="tex-math">d^2 - 4n^2 &lt; 4 - 4 \times 1 = 0</span>。这说明对任意正整数 <span class="tex-math">n</span>，该特征方程只有复根 <span class="tex-math">r_n^\pm = \dfrac{-d \pm \mathrm{i}\sqrt{4n^2 - d^2}}{2}</span>。根据常微分方程理论，我们知道必有 <span class="tex-math tex-display">T_n(t) = \mathrm{e}^{-\frac{d}{2}t}\bigl[A_n\cos(\Delta_n t) + B_n\sin(\Delta_n t)\bigr], \qquad \text{其中 } \Delta_n := \sqrt{n^2 - \frac{d^2}{4}}.</span> 此时，原方程的解为 <span class="tex-math tex-display">u(t, x) = \sum_{n=1}^\infty T_n(t)X_n(x) = \sum_{n=1}^\infty \mathrm{e}^{-\frac{d}{2}t}\bigl[A_n\cos(\Delta_n t) + B_n\sin(\Delta_n t)\bigr]\sin(nx).</span> 接下来确定系数 <span class="tex-math">A_n, B_n</span>。令 <span class="tex-math">t = 0</span>，据傅立叶系数的唯一性有 <span class="tex-math tex-display">\varphi(x) = \sum_{n=1}^\infty A_n\sin(nx) \implies A_n = \frac{2}{\pi}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x.</span> 再看时间导数的初值。据傅立叶系数唯一性，我们有 <span class="tex-math tex-display">0 = T_n'(0) = -\frac{d}{2}A_n + \Delta_n B_n \implies B_n = \frac{d}{2\Delta_n}A_n = \frac{d}{\pi\sqrt{n^2 - \frac{d^2}{4}}}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">d = 2</span>，则特征方程在 <span class="tex-math">n = 1</span> 时判别式为 <span class="tex-math">0</span>，其它情况仍为负。此时 <span class="tex-math">T_1''(t) + 2T_1'(t) + T_1(t) = 0</span> 的解为 <span class="tex-math tex-display">T_1(t) = (A_1 + B_1 t)\mathrm{e}^{-t}.</span> 而 <span class="tex-math">n \geqslant 2</span> 时仍有 <span class="tex-math tex-display">T_n(t) = \mathrm{e}^{-t}\bigl[A_n\cos(\Delta_n t) + B_n\sin(\Delta_n t)\bigr], \qquad \text{其中 } \Delta_n := \sqrt{n^2 - 1}.</span> 因此方程解的表达式为 <span class="tex-math tex-display">u(t, x) = \sum_{n=1}^\infty T_n(t)X_n(x) = (A_1 + B_1 t)\mathrm{e}^{-t} + \sum_{n=2}^\infty \mathrm{e}^{-t}\bigl[A_n\cos(\Delta_n t) + B_n\sin(\Delta_n t)\bigr].</span> <span class="exam-errata">（勘误：原文漏写了特征函数因子 <span class="tex-math">\sin x</span> 与 <span class="tex-math">\sin(nx)</span>，应为 <span class="tex-math">(A_1 + B_1 t)\mathrm{e}^{-t}\sin x + \sum_{n=2}^\infty \mathrm{e}^{-t}[A_n\cos(\Delta_n t) + B_n\sin(\Delta_n t)]\sin(nx)</span>）</span></p>
<p>下面利用初值确定系数 <span class="tex-math">A_n, B_n\ (n \geqslant 1)</span>。同样，据傅立叶系数唯一性，得 <span class="tex-math tex-display">A_n = \frac{2}{\pi}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x \qquad \forall n \geqslant 1.</span> 再看时间导数初值。据傅立叶系数唯一性，我们有 <span class="tex-math tex-display">\begin{align*}
n = 1,\quad 0 = T_1'(0) = -A_1 + B_1 &amp;\implies B_1 = A_1 = \frac{2}{\pi}\int_0^\pi \varphi(x)\sin x\,\mathrm{d}x. \\
\forall n \geqslant 2,\quad 0 = T_n'(0) = -A_n + \Delta_n B_n &amp;\implies B_n = \frac{1}{\Delta_n}A_n = \frac{2}{\sqrt{n^2 - 1}}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x.
\end{align*}</span> <span class="exam-errata">（勘误：当 <span class="tex-math">n \geqslant 2</span> 时 <span class="tex-math">B_n</span> 的分母漏写 <span class="tex-math">\pi</span>，应为 <span class="tex-math">\frac{2}{\pi\sqrt{n^2 - 1}}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x</span>）</span></p>
</dd>
</dl>
<p>(2) 当 <span class="tex-math">0 &lt; d &lt; 2</span> 时，我们有 <span class="tex-math tex-display">u(t, x) = \sum_{n=1}^\infty \mathrm{e}^{-\frac{d}{2}t} A_n\!\left[\cos(\Delta_n t) + \frac{d}{2\Delta_n}\sin(\Delta_n t)\right]\sin(nx),</span> 其中 <span class="tex-math tex-display">A_n = \frac{2}{\pi}\int_0^\pi \varphi(x)\sin(nx)\,\mathrm{d}x, \qquad \Delta_n = \sqrt{n^2 - \frac{d^2}{4}}.</span> 因为 <span class="tex-math">\varphi \in C^3([0, \pi])</span>，所以据傅立叶系数衰减性知 <span class="tex-math">A_n = O(n^{-3})</span>（实际上根据 Riemann–Lebesgue 引理应该是 <span class="tex-math">o(n^{-3})</span>），这表明方程解的表达式中的级数一致收敛且绝对收敛，并且 <span class="tex-math">\sum_n |A_n| &lt; \infty</span>。因此我们得到衰减估计 <span class="tex-math tex-display">|u(t, x)| \leqslant \mathrm{e}^{-\frac{d}{2}t}\sum_{n=1}^\infty |A_n|\!\left(1 + \frac{d}{\sqrt{4n^2 - d^2}}\right) \leqslant C\mathrm{e}^{-\frac{d}{2}t}.</span></p>
<p>(3) 当 <span class="tex-math">d = 2</span> 时，我们只需要让 <span class="tex-math">n \geqslant 2</span> 的 <span class="tex-math">O(\mathrm{e}^{-t})</span> 部分消失即可。例如，取 <span class="tex-math">\varphi(x) = \sin x</span>，则由三角函数在 <span class="tex-math">L^2([0, \pi])</span> 中的正交性知，全体 <span class="tex-math">A_n, B_n\ (n \geqslant 2)</span> 皆为零，而 <span class="tex-math">A_1 = B_1 = 1</span>，此时方程的解为 <span class="tex-math">u(t, x) = (1 + t)\mathrm{e}^{-t}\sin x</span>，而它显然满足 <span class="tex-math">\limsup_{t \to +\infty}\mathrm{e}^t|u(t, x)| = +\infty</span>。</p>
<p><strong>评分标准：</strong>满分 20 分，本题改编自习题 3.1.2。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第 <span class="tex-math">(1)</span> 问满分 12 分，其中</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>分离变量时（4 分），得到 <span class="tex-math">(1)</span> 解答的第二行得 1 分；正确求解 <span class="tex-math">X(x)</span> 的常微分方程，得 2 分；正确写出 <span class="tex-math">T_n(t)</span> 的常微分方程，得 1 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">0 &lt; d &lt; 2</span> 时（5 分），正确计算 <span class="tex-math">T_n(t)</span> 得 2 分，得到 <span class="tex-math">u(t, x)</span> 的表达式得 1 分。确定 <span class="tex-math">A_n, B_n</span> 各 1 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d = 2</span> 时（3 分），正确求得 <span class="tex-math">T_1(t)</span> 得 2 分，得到 <span class="tex-math">u(t, x)</span> 的表达式得 1 分。</p>
</dd>
</dl>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 <span class="tex-math">(2)</span> 问满分 4 分，其中必须说明 <span class="tex-math">\sum_n |A_n| &lt; \infty</span>（3 分），不等式放缩 1 分。解的表达式中的级数一致收敛性等可不说明（上课证过）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 <span class="tex-math">(3)</span> 问满分 4 分，答案不唯一。但是 <span class="tex-math">A_1, B_1</span> 必须不能为零（2 分）；且所构造的初值必须满足相容性条件（2 分），即 <span class="tex-math">\varphi(0) = \varphi(\pi) = \varphi''(0) = \varphi''(\pi) = 0</span>。</p>
</dd>
</dl>
</div>
