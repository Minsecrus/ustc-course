---
title: "2025 年秋季学期常微分方程期末试卷及参考解答"
---

# 2025 年秋季学期常微分方程期末试卷及参考解答

<div class="exam-links">

[试题](/math/ode-and-pde/2025-fall-final-ode) / [答案](/math/ode-and-pde/2025-fall-final-ode-answers) / **试题+答案** · [下载 PDF（129 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2025-fall-final-ode-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2025-fall-final-ode/2025-fall-final-ode.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题目.</span></dt>
<dd>
<p>求方程 <span class="tex-math">y'' + 4y' - 12y = (-16x + 6)\mathrm{e}^{2x} + 185\cos x</span> 的通解。（10分）</p>
<p><strong>【解答】</strong> 对应的齐次方程为 <span class="tex-math">y'' + 4y' - 12y = 0</span>. ——(1)</p>
<p>其特征方程为 <span class="tex-math">r^2 + 4r - 12 = 0</span>，解得特征根 <span class="tex-math">r_1 = -6,\ r_2 = 2</span>. ——(1)</p>
<p>因此，齐次方程的通解为 <span class="tex-math">y = C_1\mathrm{e}^{-6x} + C_2\mathrm{e}^{2x}</span>（其中 <span class="tex-math">C_1, C_2</span> 为任意常数）. ——(1)</p>
<p>非齐次项为 <span class="tex-math">(-16x + 6)\mathrm{e}^{2x} + 185\cos x</span>，我们采用待定系数法。这里求 <span class="tex-math">(-16x + 6)\mathrm{e}^{2x}</span> 和 <span class="tex-math">185\cos x</span> 的特解各两分.<span class="exam-errata">（勘误：按步骤分标记，两部分实各 3 分，合计 10 分）</span></p>
<p>首先求 <span class="tex-math">y'' + 4y' - 12y = (-16x + 6)\mathrm{e}^{2x}</span> 的特解 <span class="tex-math">y_1</span>.</p>
<p>由于 <span class="tex-math">2</span> 是特征方程的一重根，故设特解形式为 <span class="tex-math">y_1 = x(ax + b)\mathrm{e}^{2x} = (ax^2 + bx)\mathrm{e}^{2x}</span>.</p>
<p>求导： <span class="tex-math tex-display">\begin{align*}
y_1' &amp;= (2ax + b)\mathrm{e}^{2x} + 2(ax^2 + bx)\mathrm{e}^{2x} = [2ax^2 + (2a + 2b)x + b]\mathrm{e}^{2x}, \\
y_1'' &amp;= (4ax + 2a + 2b)\mathrm{e}^{2x} + 2[2ax^2 + (2a + 2b)x + b]\mathrm{e}^{2x} = [4ax^2 + (8a + 4b)x + 2a + 4b]\mathrm{e}^{2x}.
\end{align*}</span> ——(1)</p>
<p>将 <span class="tex-math">y_1</span>、<span class="tex-math">y_1'</span>、<span class="tex-math">y_1''</span> 代入方程，整理后比较系数： <span class="tex-math tex-display">\begin{align*}
[4ax^2 + (8a + 4b)x + 2a + 4b] + 4[2ax^2 + (2a + 2b)x + b] - 12(ax^2 + bx) &amp;= -16x + 6 \\
\Longrightarrow 16ax + (2a + 8b) &amp;= -16x + 6.
\end{align*}</span> ——(1)</p>
<p>比较系数得方程组： <span class="tex-math tex-display">\begin{cases}
16a = -16, \\
2a + 8b = 6.
\end{cases}</span> 解得 <span class="tex-math">a = -1,\ b = 1</span>，故 <span class="tex-math">y_1 = (-x^2 + x)\mathrm{e}^{2x}</span>. ——(1)</p>
<p>求 <span class="tex-math">y'' + 4y' - 12y = 185\cos x</span> 的特解 <span class="tex-math">y_2^*</span> 由于 <span class="tex-math">0</span> 不是特征方程的解<span class="exam-errata">（勘误：应为 <span class="tex-math">\pm\mathrm{i}</span> 不是特征方程的根，而非 <span class="tex-math">0</span>；且上下文记号为 <span class="tex-math">y_2</span>）</span>，故设特解形式为 <span class="tex-math">y_2 = A\cos x + B\sin x</span>.</p>
<p>求导： <span class="tex-math tex-display">\begin{align*}
y_2' &amp;= -A\sin x + B\cos x, \\
y_2'' &amp;= -A\cos x - B\sin x.
\end{align*}</span> ——(1)</p>
<p>代入方程整理得： <span class="tex-math tex-display">(-13A + 4B)\cos x + (-4A - 13B)\sin x = 185\cos x.</span> ——(1)</p>
<p>比较系数得方程组： <span class="tex-math tex-display">\begin{cases}
-13A + 4B = 185, \\
-4A - 13B = 0.
\end{cases}</span> 解得 <span class="tex-math">A = -13,\ B = 4</span>，故 <span class="tex-math">y_2 = -13\cos x + 4\sin x</span>. ——(1)</p>
<p>叠加得非齐次方程的特解 <span class="tex-math">y^* = y_1 + y_2 = (-x^2 + x)\mathrm{e}^{2x} - 13\cos x + 4\sin x</span>，故原方程的通解为 <span class="tex-math tex-display">y = C_1\mathrm{e}^{-6x} + C_2\mathrm{e}^{2x} + (-x^2 + x)\mathrm{e}^{2x} - 13\cos x + 4\sin x,</span> 这里 <span class="tex-math">C_1, C_2 \in \mathbb{R}</span> 为常值. ——(1)</p>
<p><strong>注记.</strong> 如果通解形式中出现多于两个的参量，扣一分。</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p>求解以下线性微分方程组的初值问题：（15分） <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = 2x - y - z + 2t, \\[6pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = 2x - y - 2z, \\[6pt]
\dfrac{\,\mathrm{d}z}{\,\mathrm{d}t} = -x + y + 2z, \\[4pt]
x(0) = 1,\ y(0) = z(0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 我们首先考虑齐次方程 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = 2x - y - z, \\[6pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = 2x - y - 2z, \\[6pt]
\dfrac{\,\mathrm{d}z}{\,\mathrm{d}t} = -x + y + 2z.
\end{cases}</span> 设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; -1 &amp; -1 \\ 2 &amp; -1 &amp; -2 \\ -1 &amp; 1 &amp; 2 \end{pmatrix}</span>， <span class="tex-math tex-display">\det(\lambda I - A) = \det\begin{pmatrix} \lambda - 2 &amp; 1 &amp; 1 \\ -2 &amp; \lambda + 1 &amp; 2 \\ 1 &amp; -1 &amp; \lambda - 2 \end{pmatrix} = (\lambda - 1)^3.</span> 该方程具有特征值 <span class="tex-math">\lambda_1 = \lambda_2 = \lambda_3 = 1</span>. ——(2) <span class="tex-math tex-display">(A - I)^2 = \begin{pmatrix} 1 &amp; -1 &amp; -1 \\ 2 &amp; -2 &amp; -2 \\ -1 &amp; 1 &amp; 1 \end{pmatrix}^2 = \begin{pmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}.</span> ——(2)</p>
<p>取 <span class="tex-math">(A - I)^2 x = 0</span> 一组线性无关解 <span class="tex-math tex-display">\xi_{10} = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},\quad \xi_{20} = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},\quad \xi_{30} = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.</span> ——(2)</p>
<p>则 <span class="tex-math tex-display">\xi_{11} = (A - I)\xi_{10} = \begin{pmatrix} 1 \\ 2 \\ -1 \end{pmatrix},\quad \xi_{21} = (A - I)\xi_{20} = \begin{pmatrix} -1 \\ -2 \\ 1 \end{pmatrix},\quad \xi_{31} = (A - I)\xi_{30} = \begin{pmatrix} -1 \\ -2 \\ 1 \end{pmatrix}.</span> ——(2)</p>
<p>故齐次方程的基解矩阵为 <span class="tex-math tex-display">\Phi(t) = \mathrm{e}^t \begin{pmatrix} 1 + t &amp; -t &amp; -t \\ 2t &amp; 1 - 2t &amp; -2t \\ -t &amp; t &amp; 1 + t \end{pmatrix}.</span> ——(2)</p>
<p>记 <span class="tex-math">f(t) = \begin{pmatrix} 2t \\ 0 \\ 0 \end{pmatrix},\ c_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}</span>，则原初值问题的解为 <span class="tex-math tex-display">\Phi(t)\Phi(0)^{-1} c_0 + \int_0^t \Phi(t)\Phi(s)^{-1} f(s)\,\mathrm{d}s = \begin{pmatrix} (3t - 1)\mathrm{e}^t + 2 \\ (6t - 8)\mathrm{e}^t + 4t + 8 \\ (4 - 3t)\mathrm{e}^t - 2t - 4 \end{pmatrix}.</span> ——(5)</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p>利用（广义）幂级数方法求解微分方程 <span class="tex-math">2x^2 y'' - x y' + (1 + x) y = 0</span>.（15分）</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span> 是正则奇点，故我们可以在 <span class="tex-math">0</span> 的邻域内用广义幂级数法求解. ——(1)</p>
<p>设解为 <span class="tex-math">y = \sum_{n=0}^{\infty} c_n x^{n+\rho}</span>，其中系数 <span class="tex-math">c_k\ (k \in \mathbb{N})</span> 和指标 <span class="tex-math">\rho</span> 待定. ——(1)</p>
<p>且 <span class="tex-math">c_0 \neq 0</span>. ——(1) <span class="tex-math tex-display">y' = \sum_{n=0}^{\infty} c_{n+1}(n + 1 + \rho)x^{n+\rho}</span> <span class="tex-math tex-display">y'' = \sum_{n=0}^{\infty} c_{n+2}(n + 1 + \rho)(n + 2 + \rho)x^{n+\rho}</span> <span class="exam-errata">（勘误：此处指标平移漏掉了 <span class="tex-math">n=0</span>（及 <span class="tex-math">y''</span> 中 <span class="tex-math">n=1</span>）项，应为 <span class="tex-math">y' = \sum_{n=0}^{\infty} c_n(n+\rho)x^{n+\rho-1}</span>、<span class="tex-math">y'' = \sum_{n=0}^{\infty} c_n(n+\rho)(n+\rho-1)x^{n+\rho-2}</span>；下一行代入原方程的表达式正确）</span></p>
<p>代入到原方程，得 <span class="tex-math tex-display">2\sum_{n=0}^{\infty} c_n(n - 1 + \rho)(n + \rho)x^{n+\rho} - \sum_{n=0}^{\infty} c_n(n + \rho)x^{n+\rho} + (1 + x)\sum_{n=0}^{\infty} c_n x^{n+\rho} = 0.</span> ——(1)</p>
<p>比较 <span class="tex-math">x^\rho</span> 的系数，得 <span class="tex-math">2\rho^2 - 3\rho + 1 = 0</span>. 解得 <span class="tex-math">\rho = 1</span> 或 <span class="tex-math">\rho = \frac{1}{2}</span>. ——(1)</p>
<p><span class="tex-math">\rho = 1</span> 时，比较 <span class="tex-math">x^{n+1}</span> 系数得 <span class="tex-math">c_n = -\dfrac{c_{n-1}}{2n^2 + n},\ \forall n \ge 1</span>. ——(1)</p>
<p>故 <span class="tex-math">c_n = (-1)^n \dfrac{c_0}{(2n+1)!!\cdot n!} = (-1)^n \dfrac{2^n c_0}{(2n+1)!}</span>. ——(2)</p>
<p>给出解 <span class="tex-math">y(x) = c_0 x \sum_{n=0}^{\infty} (-1)^n \dfrac{2^n}{(2n+1)!} x^n</span>. ——(1)</p>
<p>该解的收敛半径为 <span class="tex-math">\infty</span>，给出了 <span class="tex-math">\mathbb{R}</span> 上的经典解. ——(1)</p>
<p><span class="tex-math">\rho = \frac{1}{2}</span> 时，比较 <span class="tex-math">x^{n+\frac{1}{2}}</span> 系数得 <span class="tex-math">c_n = -\dfrac{c_{n-1}}{2n^2 - n},\ \forall n \ge 1</span>. ——(1)</p>
<p>故 <span class="tex-math">c_n = (-1)^n \dfrac{c_0}{(2n-1)!!\, n!} = (-1)^n \dfrac{2^n c_0}{(2n)!}</span>. ——(2)</p>
<p>给出解 <span class="tex-math">y(x) = c_0 x^{\frac{1}{2}} \sum_{n=0}^{\infty} (-1)^n \dfrac{2^n}{(2n)!} x^n</span>. ——(1)</p>
<p>该解在 <span class="tex-math">[0, \infty)</span> 上收敛，且在 <span class="tex-math">(0, \infty)</span> 上可微，给出了 <span class="tex-math">(0, \infty)</span> 上的经典解. ——(1)</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p>画出方程组 <span class="tex-math tex-display">\begin{cases}
\dot{x} = 2y, \\
\dot{y} = x - x^2 - y
\end{cases}</span> 在平衡点附近的相图。（15分）</p>
<p><strong>【解答】</strong> 如图，求平衡点一分，两处的作图各七分。鞍点：判断 2 分，特殊方向 2 分，作图 2 分；焦点：判断 3 分，作图 3 分；说明非线性系统与线性系统奇点类型一致且箭头方向一致（或奇点类型与稳定性一致）对于两种情况都是 1 分。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/ode-and-pde/2025-fall-final-ode-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/ode-and-pde/2025-fall-final-ode-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>注记.</strong> 平衡点 <span class="tex-math">(0, 0)</span> 为鞍点，<span class="tex-math">(1, 0)</span> 为焦点。不写出平衡点类型不扣分，但作画要准确。</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p>讨论方程组 <span class="tex-math tex-display">\begin{cases}
\dot{x} = -(x + y), \\
\dot{y} = x(1 - z) - y, \\
\dot{z} = xy - \beta z
\end{cases}</span> 零解的 Lyapunov 正向稳定性，其中参数 <span class="tex-math">\beta \ge 0</span>.（15分）</p>
<p><strong>【解答】</strong> 不妨将自变量记为 <span class="tex-math">t</span>. ——(1)</p>
<p><span class="tex-math">\beta &gt; 0</span> 时，设 <span class="tex-math">V(x, y, z) = \frac{1}{2}(x^2 + y^2 + z^2)</span>. ——(2)</p>
<p>则 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}t} V(x(t), y(t), z(t)) = x(t)\dot{x}(t) + y(t)\dot{y}(t) + z(t)\dot{z}(t) = -x^2(t) - y^2(t) - \beta z^2(t),</span> 即全导数 <span class="tex-math tex-display">V^*(x, y, z) = -x^2 - y^2 - \beta z^2.</span> ——(3)</p>
<p>由于 <span class="tex-math">V</span> 在 <span class="tex-math">(0, 0, 0)</span> 附近正定连续可微，且全导数 <span class="tex-math">V^*</span> 在 <span class="tex-math">(0, 0, 0)</span> 附近负定，故此时原系统正向渐近稳定. ——(3)</p>
<p><span class="tex-math">\beta = 0</span> 时，<span class="tex-math">V</span> 和 <span class="tex-math">\beta &gt; 0</span> 时形式一样，此时全导数在 <span class="tex-math">(0, 0, 0)</span> 附近非正，故此时原系统正向稳定. ——(3)</p>
<p>另一方面，考虑原方程的解 <span class="tex-math">(x(t), y(t), z(t)) \equiv (0, 0, \delta)</span>，这里 <span class="tex-math">\delta \neq 0</span>，可知原系统不正向渐近稳定. ——(3)</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p><span class="tex-math">y = \phi(x)</span> 是方程 <span class="tex-math tex-display">(p(x)y')' + q(x)y = 0</span> 在有界闭区间 <span class="tex-math">I</span> 上的非平凡解。如果 <span class="tex-math">0 &lt; c_1 \le p(x) \le c_2</span>，<span class="tex-math">k_1 \le q(x) \le k_2</span>，证明：（15分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>如果 <span class="tex-math">k_2 \le 0</span>，则 <span class="tex-math">\phi(x)</span> 在 <span class="tex-math">I</span> 上至多有一个零点。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>如果 <span class="tex-math">k_2 &gt; 0</span>，且 <span class="tex-math">x_1 &lt; x_2</span> 为 <span class="tex-math">\phi(x)</span> 的相邻零点，则 <span class="tex-math tex-display">x_2 - x_1 \ge \pi c_1 \sqrt{\frac{1}{c_2 k_2}}.</span></p>
</dd>
</dl>
<p>提示：如果只对 <span class="tex-math">p(x) \equiv 1</span> 这一特殊情形证明本题的两个结论，可以得 <span class="tex-math">10</span> 分。</p>
<p><strong>【解答】</strong> 不妨 <span class="tex-math">I = [a, b]</span>. 换元，设 <span class="tex-math">\bar{x}(x) = \int_a^x \frac{1}{p(s)}\,\mathrm{d}s</span>.</p>
<p>由于 <span class="tex-math">0 &lt; c_1 \le p(x) \le c_2</span>，<span class="tex-math">\bar{x}</span> 有反函数，记为 <span class="tex-math">x(\bar{x})</span>. ——(1)</p>
<p>设 <span class="tex-math">\bar{y}(\bar{x}) = y(x(\bar{x}))</span>，原方程转化为 <span class="tex-math tex-display">\frac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + p(x(\bar{x}))q(x(\bar{x}))\bar{y} = 0,</span> 定义域为 <span class="tex-math">\bar{I} = \bigl[0, \int_a^b p(s)\,\mathrm{d}s\bigr]</span>.<span class="exam-errata">（勘误：应为 <span class="tex-math">\bar{I} = \bigl[0, \int_a^b \frac{1}{p(s)}\,\mathrm{d}s\bigr]</span>）</span> ——(2)</p>
<p>我们首先对转化后的方程证明原命题。设转化后的方程的解为 <span class="tex-math">\bar{\phi}</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>将 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + p(x(\bar{x}))q(x(\bar{x}))\bar{y} = 0</span> 与 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} = 0</span> 作比较. ——(1)</p>
<p>由于 <span class="tex-math">pq \le k_2 c_1 \le 0</span>，取 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} = 0</span> 的解 <span class="tex-math">\bar{\phi}_2(\bar{x}) = \bar{x} + 1</span>，则 <span class="tex-math">\bar{\phi}_2</span> 在 <span class="tex-math">\bar{I}</span> 上没有零点. ——(2)</p>
<p>由 Sturm 比较定理，<span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + p(x(\bar{x}))q(x(\bar{x}))\bar{y} = 0</span> 在 <span class="tex-math">\bar{I}</span> 上至多只有一个零点. ——(2)</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>将 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + p(x(\bar{x}))q(x(\bar{x}))\bar{y} = 0</span> 与 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + k_2 c_2 \bar{y} = 0</span> 作比较. ——(1)</p>
<p>设 <span class="tex-math">\bar{\phi}</span> 在 <span class="tex-math">\bar{I}</span> 上的某两个相邻零点为 <span class="tex-math">\bar{x}_1 &lt; \bar{x}_2</span>. 反证法，若 <span class="tex-math">\bar{x}_2 - \bar{x}_1 &lt; \pi\sqrt{\dfrac{1}{k_2 c_2}}</span>. 由于 <span class="tex-math">pq \le k_2 c_1 \le 0</span><span class="exam-errata">（勘误：此处系误复制第 1 问，第 2 问中 <span class="tex-math">k_2 &gt; 0</span>，应为 <span class="tex-math">pq \le k_2 c_2</span>）</span>，取 <span class="tex-math">\dfrac{\,\mathrm{d}^2}{\,\mathrm{d}\bar{x}^2}\bar{y} + k_2 c_2 \bar{y} = 0</span> 的解 <span class="tex-math">\bar{\phi}_3(\bar{x}) = \sin\bigl(\sqrt{k_2 c_2}(\bar{x} - \bar{x}_1 + \varepsilon)\bigr)</span>，这里 <span class="tex-math">0 &lt; \varepsilon &lt; \pi\sqrt{\dfrac{1}{k_2 c_2}} - (\bar{x}_2 - \bar{x}_1)</span>. 则 <span class="tex-math">\bar{\phi}_3</span> 的某两个相邻零点为 <span class="tex-math">x_1 - \varepsilon,\ \pi\sqrt{\dfrac{1}{k_2 c_2}} + x_1 - \varepsilon</span>.<span class="exam-errata">（勘误：此处两处 <span class="tex-math">x_1</span> 均应为 <span class="tex-math">\bar{x}_1</span>）</span> ——(2)</p>
<p>由 Sturm 比较定理，<span class="tex-math">\bar{\phi}_3</span> 在 <span class="tex-math">[\bar{x}_1, \bar{x}_2]</span> 上至少有一个零点，矛盾！ ——(2)</p>
</dd>
</dl>
<p>由于转化后的方程有上述结论，回到原方程，由于 <span class="tex-math">\bar{\phi}(\bar{x})</span> 在 <span class="tex-math">\bar{I}</span> 上至多有一个零点，且 <span class="tex-math">(x_0\text{ 是 }\phi\text{ 的零点}) \Leftrightarrow (\bar{x}_0 := \bar{x}(x_0)\text{ 是 }\bar{\phi}\text{ 的零点})</span>，故 <span class="tex-math">\phi(x)</span> 在 <span class="tex-math">I</span> 上至多有一个零点. ——(1)</p>
<p>由于 <span class="tex-math">\dfrac{1}{c_1}(x_2 - x_1) \ge \int_{x_1}^{x_2} \dfrac{1}{p(s)}\,\mathrm{d}s \ge \pi\sqrt{\dfrac{1}{k_2 c_2}}</span>，原命题第二问成立. ——(1)</p>
</dd>
<dt><span>题目.</span></dt>
<dd>
<p>在区间 <span class="tex-math">[0, 1]</span> 上考虑 Sturm-Liouville 边值问题（15分） <span class="tex-math tex-display">\begin{cases}
y'' + (\lambda + x)y = 0, \\
y(0) = y(1) = 0.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>根据第七章 Sturm-Liouville 边值问题的理论，关于上述边值问题的特征值和特征函数，你能得到哪些结论？</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明：没有负特征值，即对于任意非零解，<span class="tex-math">\lambda \ge 0</span>.</p>
</dd>
</dl>
<p>提示：方程两边同乘 <span class="tex-math">y</span> 后再在 <span class="tex-math">[0, 1]</span> 上积分。有可能需要如下的 Cauchy-Schwarz 不等式：对于任意的区间 <span class="tex-math">I \subset \mathbb{R}</span>， <span class="tex-math tex-display">\left|\int_I f(x)g(x)\,\mathrm{d}x\right| \le \left(\int_I |f(x)|^2\,\mathrm{d}x\right)^{\frac{1}{2}} \left(\int_I |g(x)|^2\,\mathrm{d}x\right)^{\frac{1}{2}}.</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>该边值问题有无穷多个特征值 <span class="tex-math">\lambda_0 &lt; \lambda_1 &lt; \cdots</span>. ——(1)</p>
<p><span class="tex-math">\lim_{n\to\infty} \lambda_n = +\infty</span>. ——(1)</p>
<p>对应于 <span class="tex-math">\lambda_n\ (n \in \mathbb{N})</span> 的特征函数 <span class="tex-math">\phi(x, \lambda_n)</span> 在 <span class="tex-math">(0, 1)</span> 中恰好有 <span class="tex-math">n</span> 个零点. ——(1)</p>
<p>对应于 <span class="tex-math">\lambda_n\ (n \in \mathbb{N})</span>，该边值问题有且仅有一个线性无关的特征函数. ——(1)</p>
<p>当 <span class="tex-math">m \neq n</span> 时，<span class="tex-math">\int_0^1 \phi(x, \lambda_m)\phi(x, \lambda_n)\,\mathrm{d}x = 0</span>.（直接说两两正交但不给出正交的具体定义不得分）（说在 <span class="tex-math">L^2[0, 1]</span> 中正交也能得全分）——(1)</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>任取非零解 <span class="tex-math">y</span> 和 <span class="tex-math">\lambda &lt; 0</span> 满足原边值问题。按照提示，我们有 <span class="tex-math tex-display">-\int_0^1 (y')^2(x)\,\mathrm{d}x + \lambda \int_0^1 y^2(x)\,\mathrm{d}x + \int_0^1 x y^2(x)\,\mathrm{d}x = 0,</span> 故 <span class="tex-math tex-display">\lambda = \frac{\int_0^1 (y')^2(x)\,\mathrm{d}x - \int_0^1 x y^2(x)\,\mathrm{d}x}{\int_0^1 y^2(x)\,\mathrm{d}x}.</span> ——(3)</p>
<p>由于 <span class="tex-math tex-display">y(x) = \int_0^x y'(s)\,\mathrm{d}s = -\int_x^1 y'(s)\,\mathrm{d}s,</span> ——(2)</p>
<p>由 Cauchy 不等式， <span class="tex-math tex-display">|y(x)| \le \min\bigl\{x^{\frac{1}{2}}, (1 - x)^{\frac{1}{2}}\bigr\} \cdot \left(\int_0^1 (y')^2(x)\,\mathrm{d}x\right)^{\frac{1}{2}} \le \sqrt{2}\left(\int_0^1 (y')^2(x)\,\mathrm{d}x\right)^{\frac{1}{2}}.</span> <span class="exam-note">（注：实际有 <span class="tex-math">\max_{x\in[0,1]}\min\{x^{\frac{1}{2}},(1-x)^{\frac{1}{2}}\} = \frac{1}{\sqrt{2}} &lt; \sqrt{2}</span>，此处放缩为 <span class="tex-math">\sqrt{2}</span> 亦成立）</span> ——(2)</p>
<p>故 <span class="tex-math tex-display">\int_0^1 x y^2(x)\,\mathrm{d}x \le 2\int_0^1 (y')^2(x)\,\mathrm{d}x \int_0^1 x\,\mathrm{d}x = \int_0^1 (y')^2(x)\,\mathrm{d}x.</span> ——(2)</p>
<p>于是 <span class="tex-math">\lambda \ge 0</span>，原命题成立. ——(1)</p>
</dd>
</dl>
</dd>
</dl>
</div>
