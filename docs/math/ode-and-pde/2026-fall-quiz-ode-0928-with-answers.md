---
title: "2026 年秋季学期常微分方程课堂测验试卷（9 月 28 日）及参考解答"
---

# 2026 年秋季学期常微分方程课堂测验试卷（9 月 28 日）及参考解答

<div class="exam-links">

[试题](/math/ode-and-pde/2026-fall-quiz-ode-0928) / [答案](/math/ode-and-pde/2026-fall-quiz-ode-0928-answers) / **试题+答案** · [下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2026-fall-quiz-ode-0928-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2026-fall-quiz-ode-0928/2026-fall-quiz-ode-0928.tex)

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
<p><strong>【解答】</strong> (1) 对任意 <span class="tex-math">c \geqslant 0</span>，定义 <span class="tex-math tex-display">x_c(t) = \begin{cases}
0, &amp; t \leqslant c, \\
\left(\dfrac{4}{5}\right)^{5/4}(t - c)^{5/4}, &amp; t &gt; c.
\end{cases}</span> 显然 <span class="tex-math">x_c</span> 在 <span class="tex-math">t \neq c</span> 时为 <span class="tex-math">C^1</span> 函数。只需检查连接点 <span class="tex-math">t = c</span>。当 <span class="tex-math">t &gt; c</span> 时，<span class="tex-math">x_c'(t) = \left(\dfrac{4}{5}\right)^{1/4}(t - c)^{1/4}</span>，故 <span class="tex-math">\lim_{t \downarrow c} x_c'(t) = 0</span>；而在 <span class="tex-math">t &lt; c</span> 时 <span class="tex-math">x_c'(t) = 0</span>。因此 <span class="tex-math">x_c'(c) = 0</span>，从而 <span class="tex-math">x_c \in C^1(\mathbb{R})</span>。</p>
<p>当 <span class="tex-math">t \leqslant c</span> 时，<span class="tex-math">x_c'(t) = 0 = x_c(t)^{1/5}</span>；当 <span class="tex-math">t &gt; c</span> 时，<span class="tex-math">x_c(t)^{1/5} = \left(\dfrac{4}{5}\right)^{1/4}(t - c)^{1/4} = x_c'(t)</span>。在 <span class="tex-math">t = c</span> 处等式也成立，因为两边都等于 <span class="tex-math">0</span>。又由于 <span class="tex-math">c \geqslant 0</span>，有 <span class="tex-math">x_c(0) = 0</span>。因此每个 <span class="tex-math">c \geqslant 0</span> 都给出原初值问题在 <span class="tex-math">\mathbb{R}</span> 上的一个 <span class="tex-math">C^1</span> 解。不同的 <span class="tex-math">c</span> 给出的解彼此不同，所以解有无穷多个。（事实上，在离开零解以后也可以取负号，从而还可构造更多解。）</p>
<p>(2) 先寻找形如 <span class="tex-math">x_p(t) = C/t</span> 的特解。代入方程得到 <span class="tex-math">-C/t^2 = -C^2/t^2 - 1/(4t^2)</span>，即 <span class="tex-math">C^2 - C + 1/4 = 0</span>，所以 <span class="tex-math">C = 1/2</span>。因此 <span class="tex-math">x_p(t) = 1/(2t)</span> 是一个特解。</p>
<p>令 <span class="tex-math">x(t) = \dfrac{1}{2t} + \dfrac{1}{y(t)}</span>。则 <span class="tex-math tex-display">x'(t) = -\frac{1}{2t^2} - \frac{y'(t)}{y(t)^2},</span> 而 <span class="tex-math tex-display">-x(t)^2 - \frac{1}{4t^2} = -\left(\frac{1}{2t} + \frac{1}{y}\right)^2 - \frac{1}{4t^2} = -\frac{1}{2t^2} - \frac{1}{ty} - \frac{1}{y^2}.</span> 比较两式并乘以 <span class="tex-math">y^2</span>，得到 <span class="tex-math">y' = y/t + 1</span>，即 <span class="tex-math">y' - y/t = 1</span>。由于 <span class="tex-math">t &gt; 0</span>，乘以积分因子 <span class="tex-math">1/t</span> 后有 <span class="tex-math">(y/t)' = 1/t</span>，故 <span class="tex-math">y/t = \ln t + C</span>，也就是 <span class="tex-math">y = t(\ln t + C)</span>。</p>
<p>由初值 <span class="tex-math">x(1) = 0</span> 得 <span class="tex-math">0 = 1/2 + 1/y(1) = 1/2 + 1/C</span>，所以 <span class="tex-math">C = -2</span>。因此 <span class="tex-math tex-display">x(t) = \frac{1}{2t} + \frac{1}{t(\ln t - 2)} = \frac{\ln t}{2t(\ln t - 2)}.</span> 该式在 <span class="tex-math">t = 1</span> 附近有定义，并在 <span class="tex-math">t = \mathrm{e}^2</span> 处发生奇性；另一方面，原方程只在 <span class="tex-math">t &gt; 0</span> 上讨论。因此包含初始时刻 <span class="tex-math">t = 1</span> 的极大存在区间为 <span class="tex-math">(0, \mathrm{e}^2)</span>。 <span class="tex-math">\square</span></p>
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
<p><strong>【解答】</strong> <strong>解法一：计算特征向量和根向量。</strong> 记题中的系数矩阵为 <span class="tex-math">A</span>。先求特征多项式： <span class="tex-math tex-display">\det(\lambda I - A) = \det
\begin{bmatrix}
\lambda - 1 &amp; 1 &amp; -4 \\
-5 &amp; \lambda + 1 &amp; 0 \\
-4 &amp; 0 &amp; \lambda
\end{bmatrix}
= (\lambda - 4)(\lambda + 2)^2.</span> 所以特征值为 <span class="tex-math">4</span> 和 <span class="tex-math">-2</span>，其中 <span class="tex-math">-2</span> 的代数重数为 <span class="tex-math">2</span>。</p>
<p>对 <span class="tex-math">\lambda = 4</span>，方程 <span class="tex-math">(A - 4I)\bm{x} = 0</span> 为 <span class="tex-math">-3x_1 - x_2 + 4x_3 = 0</span>，<span class="tex-math">5x_1 - 5x_2 = 0</span>，<span class="tex-math">4x_1 - 4x_3 = 0</span>。后两式给出 <span class="tex-math">x_2 = x_1</span>、<span class="tex-math">x_3 = x_1</span>，第一式自动成立，所以可取特征向量 <span class="tex-math">\begin{bmatrix} 1 &amp; 1 &amp; 1 \end{bmatrix}^\top</span>。</p>
<p>对 <span class="tex-math">\lambda = -2</span>，方程 <span class="tex-math">(A + 2I)\bm{x} = 0</span> 为 <span class="tex-math">3x_1 - x_2 + 4x_3 = 0</span>，<span class="tex-math">5x_1 + x_2 = 0</span>，<span class="tex-math">4x_1 + 2x_3 = 0</span>。由后两式 <span class="tex-math">x_2 = -5x_1</span>、<span class="tex-math">x_3 = -2x_1</span>，第一式也自动成立，所以特征空间是一维的；取 <span class="tex-math">x_1 = -1</span>，得到特征向量 <span class="tex-math">\begin{bmatrix} -1 &amp; 5 &amp; 2 \end{bmatrix}^\top</span>。因此 <span class="tex-math">-2</span> 的几何重数为 <span class="tex-math">1</span>，需要再求一个根向量。</p>
<p>令 <span class="tex-math">(A + 2I)\begin{bmatrix} w_1 &amp; w_2 &amp; w_3 \end{bmatrix}^\top = \begin{bmatrix} -1 &amp; 5 &amp; 2 \end{bmatrix}^\top</span>，即 <span class="tex-math">3w_1 - w_2 + 4w_3 = -1</span>，<span class="tex-math">5w_1 + w_2 = 5</span>，<span class="tex-math">4w_1 + 2w_3 = 2</span>。取 <span class="tex-math">w_1 = 0</span>，便得到 <span class="tex-math">w_2 = 5</span>、<span class="tex-math">w_3 = 1</span>，所以可取根向量为 <span class="tex-math">\begin{bmatrix} 0 &amp; 5 &amp; 1 \end{bmatrix}^\top</span>，并且 <span class="tex-math tex-display">(A + 2I)
\begin{bmatrix}
0 \\
5 \\
1
\end{bmatrix}
=
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}.</span> 由于 <span class="tex-math">A\begin{bmatrix} -1 &amp; 5 &amp; 2 \end{bmatrix}^\top = -2\begin{bmatrix} -1 &amp; 5 &amp; 2 \end{bmatrix}^\top</span>，而 <span class="tex-math">A\begin{bmatrix} 0 &amp; 5 &amp; 1 \end{bmatrix}^\top = -2\begin{bmatrix} 0 &amp; 5 &amp; 1 \end{bmatrix}^\top + \begin{bmatrix} -1 &amp; 5 &amp; 2 \end{bmatrix}^\top</span>，直接求导即可验证相应的三个线性无关解为 <span class="tex-math tex-display">\mathrm{e}^{4t}
\begin{bmatrix}
1 \\
1 \\
1
\end{bmatrix}, \qquad
\mathrm{e}^{-2t}
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}, \qquad
\mathrm{e}^{-2t}\left(
\begin{bmatrix}
0 \\
5 \\
1
\end{bmatrix}
+ t
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
\right).</span> 于是通解可写为 <span class="tex-math tex-display">\bm{x}(t) = c_1\mathrm{e}^{4t}
\begin{bmatrix}
1 \\
1 \\
1
\end{bmatrix}
+ c_2\mathrm{e}^{-2t}
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
+ c_3\mathrm{e}^{-2t}\left(
\begin{bmatrix}
0 \\
5 \\
1
\end{bmatrix}
+ t
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
\right).</span> 代入 <span class="tex-math">t = 0</span> 以及初值 <span class="tex-math">\bm{x}(0) = \begin{bmatrix} 2 &amp; 3 &amp; 3 \end{bmatrix}^\top</span>，得到 <span class="tex-math tex-display">c_1
\begin{bmatrix}
1 \\
1 \\
1
\end{bmatrix}
+ c_2
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
+ c_3
\begin{bmatrix}
0 \\
5 \\
1
\end{bmatrix}
=
\begin{bmatrix}
2 \\
3 \\
3
\end{bmatrix}.</span> 逐分量即 <span class="tex-math">c_1 - c_2 = 2</span>，<span class="tex-math">c_1 + 5c_2 + 5c_3 = 3</span>，<span class="tex-math">c_1 + 2c_2 + c_3 = 3</span>。由第一式 <span class="tex-math">c_1 = 2 + c_2</span>，代入第三式得 <span class="tex-math">c_3 = 1 - 3c_2</span>；再代入第二式得 <span class="tex-math">7 - 9c_2 = 3</span>，所以 <span class="tex-math">c_2 = 4/9</span>，进而 <span class="tex-math">c_1 = 22/9</span>，<span class="tex-math">c_3 = -1/3</span>。</p>
<p>故初值问题的解为 <span class="tex-math tex-display">\bm{x}(t) = \frac{22}{9}\mathrm{e}^{4t}
\begin{bmatrix}
1 \\
1 \\
1
\end{bmatrix}
+ \frac{4}{9}\mathrm{e}^{-2t}
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
- \frac{1}{3}\mathrm{e}^{-2t}\left(
\begin{bmatrix}
0 \\
5 \\
1
\end{bmatrix}
+ t
\begin{bmatrix}
-1 \\
5 \\
2
\end{bmatrix}
\right)
=
\begin{bmatrix}
\dfrac{22}{9}\mathrm{e}^{4t} + \left(\dfrac{t}{3} - \dfrac{4}{9}\right)\mathrm{e}^{-2t} \\[8pt]
\dfrac{22}{9}\mathrm{e}^{4t} + \left(\dfrac{5}{9} - \dfrac{5t}{3}\right)\mathrm{e}^{-2t} \\[8pt]
\dfrac{22}{9}\mathrm{e}^{4t} + \left(\dfrac{5}{9} - \dfrac{2t}{3}\right)\mathrm{e}^{-2t}
\end{bmatrix}.
\tag*{$\square$}</span></p>
<p><strong>解法二：矩阵指数。</strong> 记号同解法一，由课本定理 3.1.3 得知 <span class="tex-math">\bm{x}(t) = \mathrm{e}^{tA}\bm{x}_0</span>。计算可得方阵 <span class="tex-math">A</span> 的特征多项式为 <span class="tex-math">(\lambda - 4)(\lambda + 2)^2</span>，于是令 <span class="tex-math">B = A + 2I</span>，则 <span class="tex-math">B</span> 的特征多项式为 <span class="tex-math">\mu^2(\mu - 6)</span>。直接算得 <span class="tex-math tex-display">B =
\begin{bmatrix}
3 &amp; -1 &amp; 4 \\
5 &amp; 1 &amp; 0 \\
4 &amp; 0 &amp; 2
\end{bmatrix}, \qquad
B^2 =
\begin{bmatrix}
20 &amp; -4 &amp; 20 \\
20 &amp; -4 &amp; 20 \\
20 &amp; -4 &amp; 20
\end{bmatrix}, \qquad
B^3 = 6B^2.</span> 因此对所有 <span class="tex-math">k \geqslant 2</span>，都有 <span class="tex-math">B^k = 6^{k-2}B^2</span>，进而计算矩阵指数可得 <span class="tex-math tex-display">\mathrm{e}^{tA} = \mathrm{e}^{-2t}\mathrm{e}^{tB} = \mathrm{e}^{-2t}\left(I + tB + \sum_{k=2}^{\infty}\frac{t^k}{k!}B^k\right) = \mathrm{e}^{-2t}\left(I + tB + \frac{B^2}{36}\sum_{k=2}^{\infty}\frac{(6t)^k}{k!}\right).</span> 而根据指数函数定义，我们有 <span class="tex-math tex-display">\sum_{k=2}^{\infty}\frac{(6t)^k}{k!} = \mathrm{e}^{6t} - 1 - 6t \quad \Rightarrow \quad \mathrm{e}^{tA} = \mathrm{e}^{-2t}\left[I + tB + \frac{\mathrm{e}^{6t} - 1 - 6t}{36}B^2\right].</span> 然后我们计算 <span class="tex-math">B\bm{x}_0 = [15, 13, 14]^\top</span>，<span class="tex-math">B^2\bm{x}_0 = [88, 88, 88]^\top</span>，所以 <span class="tex-math tex-display">\bm{x}(t) = \mathrm{e}^{tA}\bm{x}_0 = \mathrm{e}^{-2t}\left(
\begin{bmatrix}
2 \\
3 \\
3
\end{bmatrix}
+ t
\begin{bmatrix}
15 \\
13 \\
14
\end{bmatrix}
+ \frac{22}{9}(\mathrm{e}^{6t} - 1 - 6t)
\begin{bmatrix}
1 \\
1 \\
1
\end{bmatrix}
\right)
= \frac{1}{9}
\begin{bmatrix}
22\mathrm{e}^{4t} + (3t - 4)\mathrm{e}^{-2t} \\
22\mathrm{e}^{4t} + (-15t + 5)\mathrm{e}^{-2t} \\
22\mathrm{e}^{4t} + (-6t + 5)\mathrm{e}^{-2t}
\end{bmatrix}.
\tag*{$\square$}</span></p>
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
<p><strong>【解答】</strong> (1) 右端函数 <span class="tex-math">t^3 - x^3 + \lambda</span> 关于 <span class="tex-math">(t, x)</span> 光滑，所以由局部存在唯一性定理，对任意初值都有唯一极大解。只需排除有限时间爆破。</p>
<p><strong>证法一。</strong> 考察 <span class="tex-math">x(t)^2</span> 的演化，直接计算并代入方程得到 <span class="tex-math tex-display">(x(t)^2)' = 2t^3x(t) - 2x(t)^4 + 2\lambda x(t).</span> 由均值不等式得知 <span class="tex-math tex-display">2|t|^3|x| \leqslant \frac{3}{2}|t|^4 + \frac{1}{2}|x|^4, \qquad 2|\lambda||x| \leqslant \frac{3}{2}|\lambda|^{4/3} + \frac{1}{2}|x|^4.</span> 代入得到 <span class="tex-math tex-display">\begin{align*}
\frac{\,\mathrm{d}}{\,\mathrm{d}t}(x(t)^2) &amp;\leqslant 2|t|^3|x(t)| - 2|x(t)|^4 + 2|\lambda||x(t)| \\
&amp;\leqslant \frac{3}{2}t^4 + \frac{1}{2}|x(t)|^4 - 2|x(t)|^4 + \frac{3}{2}|\lambda|^{4/3} + \frac{1}{2}|x(t)|^4 \\
&amp;= \frac{3}{2}t^4 + \frac{3}{2}|\lambda|^{4/3} - |x(t)|^4 \leqslant \frac{3}{2}t^4 + \frac{3}{2}|\lambda|^{4/3}.
\end{align*}</span> 所以只要解存在于 <span class="tex-math">[0, t]</span>，积分得到 <span class="tex-math tex-display">x(t)^2 \leqslant a^2 + \frac{3}{2}\int_0^t s^4 \,\mathrm{d}s + \frac{3}{2}|\lambda|^{4/3}t = a^2 + \frac{3}{10}t^5 + \frac{3}{2}|\lambda|^{4/3}t.</span> 因此对任意有限数 <span class="tex-math">T &gt; 0</span>，我们始终有 <span class="tex-math">|x(t)|^2 \leqslant a^2 + \frac{3}{10}T^5 + \frac{3}{2}|\lambda|^{4/3}T &lt; +\infty</span> 对任意 <span class="tex-math">t \in [0, T]</span> 成立，进而据解的延拓准则知，解的正向极大存在时间必然可以延拓到 <span class="tex-math">+\infty</span>。 <span class="tex-math">\square</span></p>
<p><strong>证法二。</strong> 反设某个初值 <span class="tex-math">(a, \lambda)</span> 的极大右端存在时间为有限数 <span class="tex-math">T_+ &lt; +\infty</span>。取 <span class="tex-math">R &gt; 0</span> 使得 <span class="tex-math">R &gt; |a|</span> 且 <span class="tex-math">R^3 &gt; T_+^3 + |\lambda|</span>。我们证明在整个 <span class="tex-math">[0, T_+)</span> 上都有 <span class="tex-math">|x(t)| &lt; R</span>。</p>
<p>若不然，设解第一次碰到边界 <span class="tex-math">x = R</span> 的时刻为 <span class="tex-math">t_0 &lt; T_+</span>。在 <span class="tex-math">t_0</span> 之前有 <span class="tex-math">x(t) &lt; R</span>，而 <span class="tex-math">x(t_0) = R</span>，所以必有 <span class="tex-math">x'(t_0) \geqslant 0</span>。但由方程 <span class="tex-math tex-display">x'(t_0) = t_0^3 - R^3 + \lambda \leqslant T_+^3 + |\lambda| - R^3 &lt; 0,</span> 矛盾。同理，若解第一次碰到 <span class="tex-math">x = -R</span>，则从上方到达 <span class="tex-math">-R</span> 必有 <span class="tex-math">x'(t_0) \leqslant 0</span>，而方程给出 <span class="tex-math">x'(t_0) = t_0^3 + R^3 + \lambda \geqslant R^3 - |\lambda| &gt; 0</span>，仍为矛盾。因此 <span class="tex-math">|x(t)| &lt; R</span> 对所有 <span class="tex-math">0 \leqslant t &lt; T_+</span> 成立。</p>
<p>于是当 <span class="tex-math">t \uparrow T_+</span> 时，积分曲线 <span class="tex-math">(t, x(t))</span> 停留在一个紧集内。由解的延拓定理，解可以越过 <span class="tex-math">T_+</span> 继续延拓，这与 <span class="tex-math">T_+</span> 的极大性矛盾。因此 <span class="tex-math">T_+ = +\infty</span>，即解在 <span class="tex-math">[0, +\infty)</span> 上整体存在。 <span class="tex-math">\square</span></p>
<p>(2) 因为右端关于 <span class="tex-math">(x, \lambda)</span> 为 <span class="tex-math">C^1</span>，且第 (1) 问已经证明解在 <span class="tex-math">[0, 1]</span> 上整体存在，所以解对参数 <span class="tex-math">\lambda</span> 连续可微。固定 <span class="tex-math">a</span> 和 <span class="tex-math">\lambda</span>，令 <span class="tex-math">z(t) = \frac{\partial \varphi}{\partial \lambda}(t; a, \lambda)</span>。对方程关于 <span class="tex-math">\lambda</span> 求导，得到 <span class="tex-math tex-display">z'(t) = -3\varphi(t; a, \lambda)^2 z(t) + 1, \qquad z(0) = 0.</span> 也就是 <span class="tex-math">z' + 3\varphi^2 z = 1</span>。用积分因子解这个一阶线性方程，得到 <span class="tex-math tex-display">z(t) = \exp\!\left(-3\int_0^t \varphi(r; a, \lambda)^2 \,\mathrm{d}r\right) \int_0^t \exp\!\left(3\int_0^s \varphi(r; a, \lambda)^2 \,\mathrm{d}r\right) \,\mathrm{d}s.</span> 当 <span class="tex-math">t &gt; 0</span> 时，上式两个因子都为正，因此 <span class="tex-math">\frac{\partial \varphi}{\partial \lambda}(t; a, \lambda) &gt; 0</span>，特别地 <span class="tex-math">\frac{\partial \varphi}{\partial \lambda}(1; a, \lambda) &gt; 0</span>。</p>
<p>所以对固定的 <span class="tex-math">a</span>，函数 <span class="tex-math">\lambda \longmapsto \varphi(1; a, \lambda)</span> 严格单调递增。因此方程 <span class="tex-math">\varphi(1; a, \lambda) = b</span> 至多有一个实数解 <span class="tex-math">\lambda</span>。</p>
<p>(3) 现在令 <span class="tex-math">\lambda = \Lambda(a)</span>。由于解对初值 <span class="tex-math">a</span> 也连续可微，令 <span class="tex-math">u(t) = \frac{\partial \varphi}{\partial a}(t; a, \lambda)</span>。对原方程关于 <span class="tex-math">a</span> 求导可得 <span class="tex-math tex-display">u'(t) = -3\varphi(t; a, \lambda)^2 u(t), \qquad u(0) = 1,</span> 从而 <span class="tex-math tex-display">\frac{\partial \varphi}{\partial a}(t; a, \lambda) = \exp\!\left(-3\int_0^t \varphi(r; a, \lambda)^2 \,\mathrm{d}r\right) &gt; 0.</span> 另一方面，第 (2) 问已经证明 <span class="tex-math">\frac{\partial \varphi}{\partial \lambda}(1; a, \lambda) &gt; 0</span>。</p>
<p>对恒等式 <span class="tex-math">\varphi(1; a, \Lambda(a)) = b</span> 关于 <span class="tex-math">a</span> 求导，得到 <span class="tex-math tex-display">\frac{\partial \varphi}{\partial a}(1; a, \Lambda(a)) + \frac{\partial \varphi}{\partial \lambda}(1; a, \Lambda(a))\Lambda'(a) = 0
\quad \Rightarrow \quad
\Lambda'(a) = -\frac{\dfrac{\partial \varphi}{\partial a}(1; a, \Lambda(a))}{\dfrac{\partial \varphi}{\partial \lambda}(1; a, \Lambda(a))} &lt; 0.</span> 于是 <span class="tex-math">\Lambda'(a) &lt; 0</span> 对所有 <span class="tex-math">a \in I</span> 成立，所以 <span class="tex-math">\Lambda</span> 在 <span class="tex-math">I</span> 上严格单调递减。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
