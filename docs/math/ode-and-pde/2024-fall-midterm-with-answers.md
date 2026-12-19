---
title: "2024 年秋季学期微分方程引论期中试卷及参考解答"
---

# 2024 年秋季学期微分方程引论期中试卷及参考解答

<div class="exam-links">

[试题](/math/ode-and-pde/2024-fall-midterm) / [答案](/math/ode-and-pde/2024-fall-midterm-answers) / **试题+答案** · [下载 PDF（179 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2024-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注意：计算题只写结果不写过程，不给分。所有题目中使用的定理或者命题需要注明。</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15分）求微分方程 <span class="tex-math">\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = -\dfrac{y}{1+x} + y^2</span> 的通解。这个方程的零解是稳定的吗？</p>
<p><strong>【解答】</strong> <strong>证明.</strong>这是一个 Bernoulli 方程。显然 <span class="tex-math">y \equiv 0</span> 是一个特解。当 <span class="tex-math">y</span> 不恒为 <span class="tex-math">0</span> 时，根据该方程的计算办法，在方程两边同时除以 <span class="tex-math">y^2</span>（<span style="color: red"><span class="tex-math">5'</span></span>）并换元 <span class="tex-math">u = \dfrac{1}{y}</span> 得到线性方程 <span class="tex-math tex-display">u' - \frac{u}{x+1} + 1 = 0.</span> 解这个线性方程并换回原来的元，得到 <span class="tex-math tex-display">y(x) = \frac{1}{(1+x)(C - \ln(1+x))}.\quad\text{\textcolor{#c00}{$5'$}}</span> 零解的稳定性，指的是初值为 <span class="tex-math">0</span> 的解的稳定性，也即考虑初值不为 <span class="tex-math">0</span> 的解在无穷时间内的演化情况。该方程的零解不稳定。（<span style="color: red"><span class="tex-math">1'</span></span>）当 <span class="tex-math">C &gt; 0</span> 时，在 <span class="tex-math">x \to (\mathrm{e}^C - 1)^+</span><span class="exam-errata">（勘误：从 <span class="tex-math">x = 0</span> 出发时应为 <span class="tex-math">x \to (\mathrm{e}^C - 1)^-</span>）</span>时爆破，（<span style="color: red"><span class="tex-math">3'</span></span>）而当 <span class="tex-math">C &lt; 0</span> 时解在 <span class="tex-math">\mathbb{R}^+</span> 上趋于 <span class="tex-math">0</span>（<span style="color: red"><span class="tex-math">1'</span></span>）。从而该方程的零解不稳定。</p>
<p><strong>评注.</strong>本题考察 Bernoulli 方程的解法和稳定性概念。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>指出不稳定性的给 1 分。若写任意的 <span class="tex-math">C</span> 都在有限时间内爆破的扣 1 分。指出 <span class="tex-math">C &gt; 0</span> 时才爆破而未指出 <span class="tex-math">C &lt; 0</span> 不爆破的也得满分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出解决 Bernoulli 方程的办法，即方程两边同时除以 <span class="tex-math">y^2</span> 的即可得到 5 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>稳定性指的是无穷区间上的解的行为，所以指出 <span class="tex-math">x \to -1^+</span> 时爆破的不得分。稳定性与某个（系统演化的）起始点及其初值有关系，未指明初值的本次不扣分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>把 <span class="tex-math">y</span> 和 <span class="tex-math">x</span> 当成自治系统的变量而自行引入 <span class="tex-math">t</span> 的做法不得分。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）求线性方程组 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = y + \cos t, \\[8pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = -x + 1
\end{cases}</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>这是一个非齐次的线性方程组。对应的齐次线性方程组是 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}t}\begin{pmatrix} x \\ y \end{pmatrix}
= \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix}.\qquad \text{\textcolor{#c00}{$1'$}}</span> 系数矩阵 <span class="tex-math">\begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}</span> 的特征值为 <span class="tex-math">\mathrm{i}, -\mathrm{i}</span>，对应的特征向量分别是 <span class="tex-math">\begin{pmatrix} 1 \\ \mathrm{i}\end{pmatrix}</span> 和 <span class="tex-math">\begin{pmatrix} 1 \\ -\mathrm{i}\end{pmatrix}</span>。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p>从而基解矩阵为 <span class="tex-math">\begin{pmatrix} \mathrm{e}^{\mathrm{i}x} &amp; \mathrm{e}^{-\mathrm{i}x} \\ \mathrm{i}\mathrm{e}^{\mathrm{i}x} &amp; -\mathrm{i}\mathrm{e}^{-\mathrm{i}x} \end{pmatrix}</span><span class="exam-errata">（勘误：自变量应为 <span class="tex-math">t</span>）</span>（<span style="color: red"><span class="tex-math">1'</span></span>），实化得 <span class="tex-math">\Phi(t) = \begin{pmatrix} \cos t &amp; \sin t \\ -\sin t &amp; \cos t \end{pmatrix}</span>。<span style="color: red"><span class="tex-math">3'</span></span></p>
<p>根据常数变易法，该非齐次方程的解形如 <span class="tex-math">\Phi(t)c(t)</span>（<span style="color: red"><span class="tex-math">1'</span></span>）。代入方程知 <span class="tex-math">c'(t) = \Phi^{-1}(t)f(t)</span>（<span style="color: red"><span class="tex-math">1'</span></span>），即 <span class="tex-math tex-display">c(t) = \int_0^x \begin{pmatrix} \cos t &amp; -\sin t \\ \sin t &amp; \cos t \end{pmatrix} \begin{pmatrix} \cos t \\ 1 \end{pmatrix}
= \begin{pmatrix} \dfrac{t}{2} + \dfrac{\sin 2t}{4} + \cos t - 1 \\[6pt] \dfrac{1 - \cos 2t}{4} + \sin t \end{pmatrix}.\quad \text{\textcolor{#c00}{$2'$}}</span> <span class="exam-errata">（勘误：积分上限应为 <span class="tex-math">t</span>，积分变量应为 <span class="tex-math">s</span>）</span></p>
<p>从而该方程的特解为 <span class="tex-math tex-display">\Phi(t)\int_0^t \Phi^{-1}(s)f(s)\,\mathrm{d}s
= \begin{pmatrix} \dfrac{t\cos t}{2} + \dfrac{\sin t}{2} - \cos t + 1 \\[6pt] -\dfrac{t\sin t}{2} + \sin t \end{pmatrix}.\quad \text{\textcolor{#c00}{$2'$}}</span> 通解为 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}t}\begin{pmatrix} x \\ y \end{pmatrix}
= \Phi(t)\int_0^t \Phi^{-1}(s)f(s)\,\mathrm{d}s
= \begin{pmatrix} \dfrac{t\cos t}{2} + \dfrac{\sin t}{2} - \cos t + 1 \\[6pt] -\dfrac{t\sin t}{2} + \sin t \end{pmatrix}
+ \begin{pmatrix} \cos t &amp; \sin t \\ -\sin t &amp; \cos t \end{pmatrix}\cdot \bm{c},\quad \text{\textcolor{#c00}{$2'$}}</span> <span class="exam-errata">（勘误：左端应为 <span class="tex-math">\begin{pmatrix} x \\ y \end{pmatrix} =</span>）</span>其中 <span class="tex-math">\bm{c}</span> 是任意的常数列向量。</p>
<p><strong>评注.</strong>本题考察线性方程组的解法和常数变易法的应用。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>未对基解矩阵实化的，扣 2 分。特解部分与本答案相差基解的某线性组合的得满分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>仅直接“注意到”一个特解而无推导过程的不给分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有计算过程（计算齐次方程的基解矩阵，列出常数变易法或者特解的积分形式）并且计算结果正确的，即使过程不够完整也得满分。若计算结果错误的，按上面得分点判分。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）求微分方程 <span class="tex-math">x^2 y'' - 2xy' + 2y = x\ln x</span> 的通解。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>令 <span class="tex-math">x = \mathrm{e}^t</span>，则方程化为 <span class="tex-math tex-display">\frac{\,\mathrm{d}^2 y}{\,\mathrm{d}t^2} - 3\frac{\,\mathrm{d}y}{\,\mathrm{d}t} + 2y = t\mathrm{e}^t.\qquad \text{\textcolor{#c00}{$3'$}}</span> 计算特征方程：<span class="tex-math">\lambda^2 - 3\lambda + 2 = 0 \implies \lambda_1 = 1,\ \lambda_2 = 2</span>。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p>故它的齐次方程的通解为 <span class="tex-math">y = c_1\mathrm{e}^t + c_2\mathrm{e}^{2t}</span>，<span class="tex-math">c_1, c_2</span> 为任意常数。<span style="color: red"><span class="tex-math">2'</span></span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>经验解法：</strong>令特解为 <span class="tex-math">\phi^*(x) = t(at + b)\mathrm{e}^t</span><span class="exam-errata">（勘误：左端自变量应为 <span class="tex-math">t</span>）</span>，<span style="color: red"><span class="tex-math">4'</span></span></p>
<p>解得 <span class="tex-math tex-display">\begin{cases}
a = -\dfrac{1}{2}, \\[6pt]
b = -1.
\end{cases}
\qquad \text{\textcolor{#c00}{$2'$}}</span> 所以一个特解为 <span class="tex-math">\phi^*(x) = -t\left(\frac{1}{2}t + 1\right)\mathrm{e}^t</span>。</p>
<p>原方程的通解为 <span class="tex-math">y = c_1\mathrm{e}^t + c_2\mathrm{e}^{2t} - t\left(\frac{1}{2}t + 1\right)\mathrm{e}^t</span>。</p>
<p>化为关于 <span class="tex-math">x</span> 的式子： <span class="tex-math tex-display">y = c_1 x + c_2 x^2 - \frac{1}{2}x(\ln x)^2 - x\ln x.\qquad \text{\textcolor{#c00}{$2'$}}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>常数变易法：</strong>令 <span class="tex-math">y(x) = c_1(x)x + c_2(x)x^2</span>。<span style="color: red"><span class="tex-math">2'</span></span>（用常数变易法即得两分）</p>
<p>解出正确的 <span class="tex-math">c_1(x) = c_1 - \frac{1}{2}(\ln x)^2</span>，<span class="tex-math">c_2(x) = c_2 - \frac{1+\ln x}{x}</span>。<span style="color: red"><span class="tex-math">4'</span></span> <span class="tex-math tex-display">y = c_1 x + c_2 x^2 - \frac{1}{2}x(\ln x)^2 - x(\ln x + 1).\qquad \text{\textcolor{#c00}{$2'$}}</span></p>
</dd>
</dl>
<p><strong>评注.</strong>本题考察欧拉方程及其对应的非齐次方程解法。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>使用其他方法，计算出齐次通解即可得 7 分，算出最后解即得 15 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>最后结果要化成关于 <span class="tex-math">x</span> 的式子，占 2 分。</p>
</dd>
</dl>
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
<p><strong>【解答】</strong> <strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>先解平衡点：考虑 <span class="tex-math tex-display">\begin{cases}
2y + xy = 0, \\
x + y = 0.
\end{cases}</span> 解得 <span class="tex-math">(x, y) = (-2, 2),\ (0, 0)</span>。即平衡点为 <span class="tex-math">(-2, 2)</span> 和 <span class="tex-math">(0, 0)</span>。（<span style="color: red"><span class="tex-math">3'</span></span>）</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>对于 <span class="tex-math">(0, 0)</span>，对应的线性化系统为 <span class="tex-math tex-display">\begin{cases}
\dot{x} = 2y, \\
\dot{y} = x + y.
\end{cases}</span> 其系数矩阵的行列式为 <span class="tex-math">D = \begin{vmatrix} 0 &amp; 2 \\ 1 &amp; 1 \end{vmatrix} = -2 &lt; 0</span>，从而 <span class="tex-math">(0, 0)</span> 是鞍点。（<span style="color: red"><span class="tex-math">2'</span></span>）</p>
<p>因此，它有两个特殊方向。设特殊方向为 <span class="tex-math">y = kx</span>，则 <span class="tex-math">k = \dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = \dfrac{x+y}{2y} = \dfrac{1+k}{2k}</span>，解得 <span class="tex-math">k_1 = 1</span>（<span style="color: red"><span class="tex-math">1'</span></span>），<span class="tex-math">k_2 = -\dfrac{1}{2}</span>（<span style="color: red"><span class="tex-math">1'</span></span>）。再注意到向量场 <span class="tex-math">\vec{f} = (2y, x+y)</span> 在 <span class="tex-math">(1, 0)</span> 处的取值为 <span class="tex-math">(0, 1)</span>，可以作出如图 (a) 所示的相图（<span style="color: red"><span class="tex-math">2'</span></span>）。</p>
<p>由于 <span class="tex-math">xy = o(r)\ (r \to 0)</span>，且 <span class="tex-math">xy</span> 在 <span class="tex-math">(0, 0)</span> 的任意邻域内对 <span class="tex-math">x, y</span> 均连续可微，故原系统在 <span class="tex-math">(0, 0)</span> 附近的相图也类似。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>对于 <span class="tex-math">(-2, 2)</span>，令 <span class="tex-math">\begin{cases} \tilde{x} = x + 2, \\ \tilde{y} = y - 2, \end{cases}</span> 则方程组化为 <span class="tex-math tex-display">\begin{cases}
\dot{\tilde{x}} = \tilde{x}(\tilde{y} + 2), \\
\dot{\tilde{y}} = \tilde{x} + \tilde{y}.
\end{cases}</span> 对应的线性化系统为 <span class="tex-math tex-display">\begin{cases}
\dot{\tilde{x}} = 2\tilde{x}, \\
\dot{\tilde{y}} = \tilde{x} + \tilde{y}.
\end{cases}</span> 系数矩阵的行列式为 <span class="tex-math">D = 2</span>，迹为 <span class="tex-math">T = 3</span>，由于 <span class="tex-math">T^2 = 9 &gt; 4D = 8</span>，平衡点 <span class="tex-math">(\tilde{x}, \tilde{y}) = (0, 0)</span> 为双向结点（不稳定结点）。设特征方向为 <span class="tex-math">\tilde{y} = k\tilde{x}</span>，则 <span class="tex-math">k = \dfrac{\,\mathrm{d}\tilde{y}}{\,\mathrm{d}\tilde{x}} = \dfrac{\tilde{x}+\tilde{y}}{2\tilde{x}} = \dfrac{1+k}{2}</span>，解得 <span class="tex-math">k = 1</span>。又当 <span class="tex-math">\tilde{x} = 0</span> 时 <span class="tex-math">\dot{\tilde{x}} = 0</span>，故 <span class="tex-math">\tilde{x} = 0</span> 也是一个特殊方向。再注意到向量场 <span class="tex-math">\vec{f} = (2\tilde{x}, \tilde{x}+\tilde{y})</span> 在 <span class="tex-math">(0, 1)</span> 处取 <span class="tex-math">(0, 1)</span>，可以作出如图 (b) 所示的相图。（<span style="color: red"><span class="tex-math">6'</span></span>）</p>
<p>由于 <span class="tex-math">\tilde{x}\tilde{y} = o(\tilde{r})\ (\tilde{r} \to 0)</span>，且 <span class="tex-math">\tilde{x}\tilde{y}</span> 在 <span class="tex-math">(\tilde{x}, \tilde{y}) = (0, 0)</span> 附近的小邻域内对 <span class="tex-math">x, y</span> 连续可微，故原系统在 <span class="tex-math">(-2, 2)</span> 附近相图与线性化系统附近的相图类似。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>全平面相图如图 (c) 所示（蓝色虚线为 <span class="tex-math">\dot{x} = 0</span> 零斜线 <span class="tex-math">x = -2</span> 与 <span class="tex-math">y = 0</span>，红色虚线为 <span class="tex-math">\dot{y} = 0</span> 零斜线 <span class="tex-math">y = -x</span>）。</p>
</dd>
</dl>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/ode-and-pde/2024-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/ode-and-pde/2024-fall-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/ode-and-pde/2024-fall-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>评注.</strong>本题考察绘制平面动力系统的相图。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第一问：平衡点 3 分；若只写了一个平衡点，相图画对得 6 分；相图类型 2 分，特殊方向每个 1 分，相图方向完全正确再得 2 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第二问：零斜线求对得 1 分，全局箭头方向画出来/部分正确得 3 分，完全正确得 5 分。</p>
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
<p><strong>【解答】</strong> <strong>证明.</strong>首先尝试线性近似，近似后的方程是 <span class="tex-math tex-display">\begin{cases}
\dot{x} = \epsilon x + 2y, \\
\dot{y} = -x + \epsilon y, \\
\dot{z} = 0.
\end{cases}</span> 对应矩阵的特征值是 <span class="tex-math">\epsilon + \sqrt{2}\mathrm{i},\ \epsilon - \sqrt{2}\mathrm{i},\ 0</span>。<span style="color: red"><span class="tex-math">2'</span></span> 于是如果 <span class="tex-math">\epsilon &gt; 0</span>，零解是不稳定的。<span style="color: red"><span class="tex-math">4'</span></span></p>
<p>对于 <span class="tex-math">\epsilon \leqslant 0</span> 的情况，线性近似无法判断，于是考虑 Lyapunov 第二方法。待定如下形式的 Lyapunov 函数 <span class="tex-math tex-display">V(x, y, z) = ax^2 + by^2 + cz^2,</span> 取 <span class="tex-math">a, b, c &gt; 0</span> 即可保证正定性。下面计算 <span class="tex-math tex-display">\begin{align*}
V^*(x, y, z)
&amp;= 2ax(\epsilon x + 2y)(z+1) + 2by(-x + \epsilon y)(z+1) + 2cz(-z^5) \\
&amp;= 2a\epsilon(z+1)x^2 + 2b\epsilon(z+1)y^2 - 2cz^6 + (4a - 2b)xy(z+1).
\end{align*}</span> 可见如果 <span class="tex-math">\epsilon &lt; 0</span>，并且取 <span class="tex-math">4a = 2b</span>，就使得 <span class="tex-math">V^*</span> 在 <span class="tex-math">0</span> 的空心邻域 <span class="tex-math">\{z &gt; -1\} \setminus \{0\}</span> 内小于 <span class="tex-math">0</span>。<span style="color: red"><span class="tex-math">3'</span></span> 于是零解是渐近稳定的。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p>最后对于 <span class="tex-math">\epsilon = 0</span> 的情况，同上构造 <span class="tex-math">b = 2a,\ c &gt; 0</span> 的 Lyapunov 函数，<span style="color: red"><span class="tex-math">2'</span></span> 零解是稳定的。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p>判断零解是否渐近稳定（不占分数），我们要单独处理。重写方程如下： <span class="tex-math tex-display">\begin{cases}
\dot{x} = 2y(z+1), \\
\dot{y} = -x(z+1), \\
\dot{z} = -z^5.
\end{cases}</span> 于是考虑函数 <span class="tex-math">V(x, y, z) = x^2 + 2y^2</span>。虽然它不满足在 <span class="tex-math">0</span> 附近正定，但 <span class="tex-math tex-display">V^*(x, y, z) = 2x \cdot 2y(z+1) + 4y \cdot (-x(z+1)) = 0,</span> 所以从任意 <span class="tex-math">(x_0, y_0) \ne (0, 0)</span> 出发的解都不会趋于 <span class="tex-math">0</span>，从而此时零解不是渐近稳定的。</p>
<p><strong>评注.</strong>本题考察自治系统的稳定性判断。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\epsilon &gt; 0,\ \epsilon = 0,\ \epsilon &lt; 0</span> 情况各 <span class="tex-math">4, 5, 4</span> 分。特征值求出 2 分。<span class="tex-math">\epsilon = 0</span> 情况下构造函数 2 分，结论正确 2 分。<span class="tex-math">\epsilon &lt; 0</span> 情况下构造函数 3 分，结论正确 2 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>没有求出特征值，但是在证明 <span class="tex-math">\epsilon &gt; 0</span> 不稳定时指出特征值实部为正也可得 2 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>先解出 <span class="tex-math">z = \operatorname{sgn}(z_0)\left(\dfrac{1}{4t + \frac{1}{z_0^4}}\right)^{\frac{1}{4}}\ (z_0 \ne 0)</span>，再对二维系统 <span class="tex-math">(x, y)</span> 讨论稳定性的做法不得分；因为新的二维线性化方程 <span class="tex-math tex-display">\begin{cases}
\dot{x} = (\epsilon x + 2y)\left(\operatorname{sgn}(z_0)\left(\dfrac{1}{4t + \frac{1}{z_0^4}}\right)^{\frac{1}{4}} + 1\right), \\[10pt]
\dot{y} = (-x + \epsilon y)\left(\operatorname{sgn}(z_0)\left(\dfrac{1}{4t + \frac{1}{z_0^4}}\right)^{\frac{1}{4}} + 1\right)
\end{cases}</span> 是变系数矩阵系统，不能直接用常系数定理判断稳定性。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>判断 <span class="tex-math">\epsilon \leqslant 0</span> 稳定性时，直接说明 <span class="tex-math">\epsilon = 0</span> 稳定或者 <span class="tex-math">\epsilon &lt; 0</span> 渐近稳定不得分。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>讨论 <span class="tex-math">\epsilon = 0</span> 稳定性时，构造的 Lyapunov 函数不是正定的或者 <span class="tex-math">V^*</span> 不恒小于等于 <span class="tex-math">0</span>，本情况至多得 2 分。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>讨论 <span class="tex-math">\epsilon &lt; 0</span> 稳定性时，构造的 Lyapunov 函数不是正定的或者 <span class="tex-math">V^*</span> 不是负定的，本情况至多得 2 分。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = A(t)x</span>。如果 <span class="tex-math">A(t)</span> 在 <span class="tex-math">[0, \infty)</span> 上连续且 <span class="tex-math">\displaystyle\int_0^\infty \operatorname{tr}(A(s))\,\mathrm{d}s = +\infty</span>，证明：该方程组至少有一个解在 <span class="tex-math">[0, \infty)</span> 上无界。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>设方程组的 <span class="tex-math">n</span> 个线性无关解为 <span class="tex-math">y_1(x), y_2(x), \dots, y_n(x)</span>。由 Liouville 公式： <span class="tex-math tex-display">W(x) = \det\bigl(y_1(x), y_2(x), \dots, y_n(x)\bigr) = W(0)\exp\left(\int_0^x \operatorname{tr} A(s)\,\mathrm{d}s\right),\qquad \text{\textcolor{#c00}{$3'$}}</span> 其中 <span class="tex-math">W(0) \ne 0</span>。（<span style="color: red"><span class="tex-math">1'</span></span>）</p>
<p>反证法。若方程组所有解在 <span class="tex-math">[0, +\infty)</span> 上均有界，那么 <span class="tex-math">y_1(x), y_2(x), \dots, y_n(x)</span> 在 <span class="tex-math">[0, +\infty)</span> 上均有界，从而 <span class="tex-math">W(x)</span> 在 <span class="tex-math">[0, +\infty)</span> 上也有界。（<span style="color: red"><span class="tex-math">3'</span></span>）</p>
<p>但当 <span class="tex-math">x \to +\infty</span> 时，<span class="tex-math">|W(x)| = |W(0)|\exp\left(\int_0^x \operatorname{tr} A(s)\,\mathrm{d}s\right) \to +\infty</span>（<span style="color: red"><span class="tex-math">3'</span></span>），这与 <span class="tex-math">W(x)</span> 在 <span class="tex-math">[0, +\infty)</span> 上有界矛盾！</p>
<p><strong>评注.</strong>没有写出 Liouville 公式，其他得分点不得分。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">\theta(x)</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
\theta'(x) = \dfrac{1}{2} + x^2 - 2x\sin^2\theta(x), \quad x \in [0, 1], \\[6pt]
\theta(0) = 1.
\end{cases}</span> 证明：对于任意的 <span class="tex-math">x \in [0, 1]</span>，<span class="tex-math">\theta(x) &gt; 0</span>。</p>
<p><strong>【解答】</strong> <strong>证明.</strong>反证法。若存在 <span class="tex-math">x_1 \in [0, 1]</span> 使得 <span class="tex-math">\theta'(x_1) \leqslant 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\theta(x_1) \leqslant 0</span>）</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\theta(x_1) = 0</span>，则 <span class="tex-math">\theta'(x_1) &gt; 0</span>。此时，如果任意的 <span class="tex-math">t \in (0, x_1)</span> 均有 <span class="tex-math">\theta(t) \geqslant 0</span>，则由导数定义知 <span class="tex-math">\theta'(x_1) \leqslant 0</span>，矛盾。故存在 <span class="tex-math">x_2 \in [0, 1]</span> 使得 <span class="tex-math">\theta(x_2) &lt; 0</span>，从而约化为下一种情况。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">\theta(x_2) &lt; 0</span>，考虑集合 <span class="tex-math">\{y \in [0, x_2) : \theta(y) \geqslant 0\}</span>。由介值定理及初值条件，该集合非空，从而由确界定理知其有最小上界 <span class="tex-math">x_3 = \sup\{y \in [0, x_2) : \theta(y) \geqslant 0\}</span>。则 <span class="tex-math">\theta(x_3) = 0</span> 且任意的 <span class="tex-math">y \in (x_3, x_2)</span>，有 <span class="tex-math">\theta(y) &lt; 0</span>，从而 <span class="tex-math">\theta'(x_3) \leqslant 0</span>，矛盾！</p>
</dd>
</dl>
<p>两种情况均不成立，故 <span class="tex-math">\theta(x) &gt; 0</span> 恒成立。</p>
<p><strong>评注.</strong>本题方法极多，以上解答只是给出一个示例。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若使用了数学分析做法且没有明确最小点的取法和导数为什么小于等于 <span class="tex-math">0</span> 得到矛盾，得 10 分。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若用比较定理，没有明确到底和谁比较/忘记使用比较定理得 10 分；比较的对象错误得 5 分，有大概四种正确的比较。</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">f(x, y)</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的连续函数，并且对 <span class="tex-math">y</span> 满足李普希兹条件，即存在 <span class="tex-math">L &gt; 0</span> 使得对于任意的 <span class="tex-math">y_1, y_2 \in \mathbb{R}</span>， <span class="tex-math tex-display">|f(x, y_1) - f(x, y_2)| \le L|y_1 - y_2|.</span> 证明：初值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = f(x, y)\sin(2x), \\[8pt]
y(0) = 0
\end{cases}</span> 的解 <span class="tex-math">y(x)</span> 在 <span class="tex-math">(-\infty, +\infty)</span> 上存在。</p>
<p><strong>【解答】</strong> <strong>证明一（Picard 迭代 + 解的拼接）.</strong>设 <span class="tex-math">g(x, y) = f(x, y)\sin(2x)</span>，则 <span class="tex-math">g(x, y)</span> 也对 <span class="tex-math">y</span> 满足一致 Lipschitz 条件。从而由 Picard 存在唯一性定理（或 Peano 存在性定理）知该初值问题在局部存在解。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p>由 <span class="tex-math">g(x, y) \in C(\mathbb{R}^2)</span> 和延伸定理知该解可以延伸到 <span class="tex-math">\mathbb{R}^2</span> 的边界。<span style="color: red"><span class="tex-math">2'</span></span></p>
<p><span style="color: blue!70!black"><strong>断言：</strong></span>在任意闭区间 <span class="tex-math">[-M, M]</span> 上，该初值问题存在解。考虑 Picard 序列：<span class="tex-math">y_0 = 0</span>，<span class="tex-math">y_1(x) = \int_0^x f(s, 0)\sin(2s)\,\mathrm{d}s</span>， <span class="tex-math tex-display">y_{n+1}(s) = \int_0^x f(s, y_n(s))\sin(2s)\,\mathrm{d}s.</span> <span class="exam-errata">（勘误：上式左端应为 <span class="tex-math">y_{n+1}(x)</span>）</span> 由于 <span class="tex-math">f \in C(\mathbb{R}^2)</span>，这定义是合理的。记 <span class="tex-math">M' = \max_{0 \leqslant x \leqslant M} |f(x, 0)|</span>，有 <span class="tex-math tex-display">\begin{align*}
|y_{n+1}(x) - y_n(x)|
&amp;\leqslant \int_0^x |f(s, y_n(s)) - f(s, y_{n-1}(s))|\,\mathrm{d}s \\
&amp;\leqslant L\int_0^x |y_n(s) - y_{n-1}(s)|\,\mathrm{d}s \\
&amp;\leqslant L^n \int_0^x \int_0^{x_1} \cdots \int_0^{x_{n-1}} |y_1(x_n)|\,\mathrm{d}x_n \,\mathrm{d}x_{n-1} \cdots \,\mathrm{d}x
\leqslant \frac{M'L^n}{n!},
\end{align*}</span> <span class="exam-errata">（勘误：最外层积分微元应为 <span class="tex-math">\,\mathrm{d}x_1</span>，且严格估计在 <span class="tex-math">[0, M]</span> 上应含因子 <span class="tex-math">M^{n+1}</span> 得 <span class="tex-math">\frac{M' L^n M^{n+1}}{(n+1)!}</span>）</span></p>
<p>从而 <span class="tex-math">|y_{n+1}(x)| \leqslant \sum_{i=1}^n |y_{i+1}(x) - y_i(x)| + |y_1(x)| \leqslant M'(1 + \mathrm{e}^L)</span><span class="exam-errata">（勘误：按上注应为 <span class="tex-math">M'M\mathrm{e}^{LM}</span>）</span>。根据 Weierstrass 判别法，<span class="tex-math">\{y_n\}_{n \in \mathbb{N}}</span> 在 <span class="tex-math">[0, M]</span> 上一致收敛。可以验证该收敛函数就是原方程的解。从而方程在 <span class="tex-math">[-M, M]</span> 上存在解，记为 <span class="tex-math">y_0(x)</span>。<span style="color: red"><span class="tex-math">6'</span></span></p>
<p><span style="color: blue!70!black"><strong>断言：</strong></span>上述解可以延伸到 <span class="tex-math">\mathbb{R}</span>。对初值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = f(x, y)\sin(2x), \\[6pt]
y(M) = y_0(M),
\end{cases}</span> 根据 Picard 存在唯一性定理知该方程存在唯一解。重复上述过程知这个解可以延伸到 <span class="tex-math">[M, 2M]</span> 上。由局部唯一性，这个解与上一步的解可以拼接，从而得到一个 <span class="tex-math">[0, 2M]</span> 上的解。对 <span class="tex-math">kM,\ k \in \mathbb{Z}</span> 重复这个过程可以得到一个 <span class="tex-math">\mathbb{R}</span> 上的解。于是原初值问题在 <span class="tex-math">\mathbb{R}</span> 上存在解。<span style="color: red"><span class="tex-math">5'</span></span></p>
<p><strong>证明二（延伸定理）.</strong>局部存在性和唯一性同上。<span style="color: red"><span class="tex-math">4'</span></span></p>
<p>由于 <span class="tex-math">g(x, y) = f(x, y)\sin(2x)</span> 也是全局 Lipschitz 的， <span class="tex-math tex-display">|g(x, y)| \leqslant L|y| + |g(x, 0)|.\qquad \text{\textcolor{#c00}{$4'$}}</span> 设某一解的存在区间仅为有限的 <span class="tex-math">(a, b)</span>，对 <span class="tex-math">(a - 1, b + 1)</span> 应用定理 0.1。</p>
<p><strong>定理 0.1.</strong>考虑微分方程 <span class="tex-math tex-display">\begin{equation*}
y' = f(x, y), \tag{1}
\end{equation*}</span> 其中函数 <span class="tex-math">f(x, y)</span> 在条形区域 <span class="tex-math">D : a &lt; x &lt; b,\ -\infty &lt; y &lt; +\infty</span> 内连续，并且满足 <span class="tex-math tex-display">|f(x, y)| \leqslant A(x)|y| + B(x),</span> 这里 <span class="tex-math">A(x) \geqslant 0,\ B(x) \geqslant 0</span> 在 <span class="tex-math">(a, b)</span> 上连续，则方程 (1) 的解在 <span class="tex-math">(a, b)</span> 上存在。</p>
<p>取 <span class="tex-math">A(x) = L,\ B(x) = |f(x, 0)|</span>，<span style="color: red"><span class="tex-math">7'</span></span> 得该方程的所有解在 <span class="tex-math">(a - 1, b + 1)</span> 上存在，与前述假设矛盾。故存在 <span class="tex-math">\mathbb{R}</span> 上的解。</p>
<p><strong>评注.</strong>本题考察解的存在区间的论述。要说明解的存在区间，要么通过构造，要么通过控制。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>仅说对任意的 <span class="tex-math">M &gt; 0</span> 在 <span class="tex-math">[-M, M]</span> 上存在解，不能推出存在一个 <span class="tex-math">\mathbb{R}</span> 上的解，因为每个 <span class="tex-math">[-M, M]</span> 上造出来的解可能不同；做到这里得 10 分。正确的书写办法应假设存在区间有限，再用反证法说明这不可能。只默写了 Picard 存在唯一性定理证明的得 2 分，定理默写错误的不得分。延伸定理应对 <span class="tex-math">\mathbb{R}^2</span> 使用，对小矩形使用延伸定理的不得分。只报定理名字而不说明内容的，只报定理名字而把结论说错的均不得分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>可以利用比较定理，<span class="tex-math">-1 - |f(x, y)| &lt; |f(x, y)\sin(2x)| &lt; |f(x, y)| + 1</span>，从而考虑方程 <span class="tex-math tex-display">\begin{cases} \dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = |f(x, y)| + 1, \\ y(0) = 0 \end{cases}
\qquad\text{和}\qquad
\begin{cases} \dfrac{\,\mathrm{d}y}{\,\mathrm{d}x} = -|f(x, y)| - 1, \\ y(0) = 0, \end{cases}</span> 用这两个方程的解控制原方程。注意第一比较定理的方程右侧不等式是严格的，从而任意解可以比较；第二比较定理不严格，需要限制为最大（最小）解。比较定理用错者不得分；右端采用线性函数控制而把 <span class="tex-math">f(x, 0)</span> 写成 <span class="tex-math">f(0, 0)</span> 的不得分；考虑第二比较定理而未写清楚唯一性的不得分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>可以用定理 0.1 的证明思路：若解 <span class="tex-math">\varphi(x)</span> 的存在区间有限，设为 <span class="tex-math">(*, x_0)</span>，取 <span class="tex-math">x_1 = x_0 - \frac{1}{4L},\ h = \frac{1}{2L}</span>，在 <span class="tex-math">[x_1 - h, x_1 + h]</span> 处 <span class="tex-math">f(x, \varphi(x_1))</span> 的最大值为 <span class="tex-math">M</span>，此时 <span class="tex-math">|y - y_0| \leqslant b</span> 中有 <span class="tex-math tex-display">|f(x, y)| \leqslant |f(x, y) - f(x, \varphi(x_0))| + |f(x, \varphi(x_0))| \leqslant bL + M,</span> 取充分大的 <span class="tex-math">b</span> 使得 <span class="tex-math">h \leqslant \frac{b}{bL+M} \leqslant \frac{b}{M'}</span>，其中 <span class="tex-math">M' = \max_{(x,y)\in D} |f(x, y)|</span>，<span class="tex-math">D = \{(x, y) : |x - x_0| \leqslant h,\ |y - y_0| \leqslant b\}</span>。根据 Picard 存在唯一性定理知解可以延拓到 <span class="tex-math">[x_1 - h, x_1 + h]</span> 处，而 <span class="tex-math">x_1 + h = x_0 + \frac{1}{4L} &gt; x_0</span>，与存在区间有限矛盾。没有写出 <span class="tex-math">h, b, M</span> 而只写“充分大”“充分小”“靠近”等词语的均不得分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>弱化命题（如假设 <span class="tex-math">f(x, y)</span> 有界）或未完整证明的不给分。</p>
</dd>
</dl>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由解对初值的连续依赖性，已知 <span class="tex-math">\varphi(t)</span> 是解，且 <span class="tex-math">\varphi(0) = a,\ \varphi'(0) = \alpha_0</span>，而 <span class="tex-math">\theta(t)</span> 是 (E) 以 <span class="tex-math">\theta(0) = a,\ \theta'(0) = \alpha</span> 且 <span class="tex-math">|\alpha - \alpha_0|</span> 充分小的解。故 <span class="tex-math">\theta(t)</span> 也在 <span class="tex-math">[0, 1]</span> 上存在。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由 <span class="tex-math tex-display">\begin{equation*}
\frac{\,\mathrm{d}^2}{\,\mathrm{d}t^2}\theta(t, \alpha) = f(t, \theta(t, \alpha), \theta'(t, \alpha)) \tag{3}
\end{equation*}</span> 和 <span class="tex-math">f \in C^1([0, 1] \times \mathbb{R}\times \mathbb{R})</span>，根据解对初值的连续可微性，<span class="tex-math">\theta(t, \alpha)</span> 关于 <span class="tex-math">\alpha</span> 可微。对 (3) 两边同时关于 <span class="tex-math">\alpha</span> 求导，得到 <span class="tex-math tex-display">\begin{equation*}
\frac{\partial^2}{\partial t^2}\frac{\partial \theta}{\partial \alpha}(t, \alpha)
= \frac{\partial f}{\partial x}(t, \theta(t, \alpha), \theta'(t, \alpha))\frac{\partial \theta}{\partial \alpha}(t, \alpha)
+ \frac{\partial f}{\partial y}(t, \theta(t, \alpha), \theta'(t, \alpha))\frac{\partial}{\partial t}\frac{\partial \theta}{\partial \alpha}(t, \alpha). \tag{4}
\end{equation*}</span> 由 <span class="tex-math">f(t, x, y)</span> 可微，从而是局部 Lipschitz 的。因此，(E) 的初值问题的解是唯一的。故当 <span class="tex-math">\alpha = \alpha_0</span> 时，<span class="tex-math">\theta(t, \alpha_0) = \varphi(t),\ \frac{\,\mathrm{d}}{\,\mathrm{d}t}\theta(t, \alpha_0) = \varphi'(t)</span>。因此，在 (4) 中令 <span class="tex-math">\alpha = \alpha_0</span>，得 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
u''(t) = \dfrac{\partial f}{\partial x}(t, \varphi(t), \varphi'(t))u(t) + \dfrac{\partial f}{\partial y}(t, \varphi(t), \varphi'(t))u'(t), \\[8pt]
u(0) = 0,\quad u'(0) = 1.
\end{cases} \tag{5}
\end{equation*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由于 <span class="tex-math">u(0) = 0,\ u'(0) = 1</span> 知存在 <span class="tex-math">\bar{x} &gt; 0</span>，s.t. 在 <span class="tex-math">(0, \bar{x}]</span> 上 <span class="tex-math">u &gt; 0</span>。下证任意的 <span class="tex-math">t \in (0, 1]</span> 都有 <span class="tex-math">u(t) &gt; 0</span>。否则存在 <span class="tex-math">t_1 \leqslant 1</span> 使得任意的 <span class="tex-math">0 &lt; t &lt; t_1</span> 都有 <span class="tex-math">u(t) &gt; 0</span> 但 <span class="tex-math">u(t_1) = 0</span>。令 <span class="tex-math">v(t) = u'(t)</span>，则 <span class="tex-math tex-display">v'(t) - \frac{\partial f}{\partial y}(t, \varphi(t), \varphi'(t))v(t) = \frac{\partial f}{\partial x}(t, \varphi(t), \varphi'(t))u(t).</span> 这是一个一阶线性方程。可以解得 <span class="tex-math tex-display">v(t) = \int_0^t \mathrm{e}^*\frac{\partial f}{\partial x}u(s)\,\mathrm{d}s</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\mathrm{e}^*</span> 略记积分因子，且漏写了初值项 <span class="tex-math">v(0)\exp\bigl(\int_0^t \frac{\partial f}{\partial y}\,\mathrm{d}\tau\bigr) = \exp\bigl(\int_0^t \frac{\partial f}{\partial y}\,\mathrm{d}\tau\bigr) &gt; 0</span>，仍得 <span class="tex-math">v(t) &gt; 0</span>）</span>。故 <span class="tex-math">v(t) = u'(t) &gt; 0,\ \forall t \in [0, t_1]</span>。从而 <span class="tex-math tex-display">u(t_1) = \int_0^{t_1} u'(s)\,\mathrm{d}s &gt; 0,</span> 矛盾。再利用公式可得 <span class="tex-math">v(t) &gt; 0,\ \forall t \in [0, 1]</span>。特别地，<span class="tex-math">u(1) = \theta(1, \alpha_0) &gt; 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">u(1) = \frac{\partial \theta}{\partial \alpha}(1, \alpha_0) &gt; 0</span>）</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>令 <span class="tex-math">F(\alpha, \beta) = \theta(1, \alpha) - \beta</span>，则 <span class="tex-math">F(\alpha_0, b) = 0</span>。由隐函数定理，只要证明 <span class="tex-math">F'_\alpha(1, \alpha_0) &gt; 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">F'_\alpha(\alpha_0, b) &gt; 0</span>）</span>，此时任意的 <span class="tex-math">|\beta - b|</span> 充分小，都存在 <span class="tex-math">\alpha = \alpha(\beta)</span> 使得 <span class="tex-math">\theta(1, \alpha) = \beta</span>。而 <span class="tex-math">F'_\alpha(1, \alpha_0) = u(1, \alpha_0) &gt; 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">u(1) &gt; 0</span>）</span>。令 <span class="tex-math">\theta</span> 是 <span class="tex-math tex-display">\begin{cases}
x'' = f(t, x, x'), \\
x(0) = \alpha,\ x'(0) = \alpha(\beta)
\end{cases}</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">x(0)</span> 应为 <span class="tex-math">a</span>）</span>的解，则 <span class="tex-math">\theta(1) = \beta</span>。</p>
</dd>
</dl>
<p><strong>评注.</strong>本题较为综合，其中技巧多为 S-L 边值问题的证明过程中所见。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>指出连续依赖性即可得 5 分，未指出连续依赖仅说明 <span class="tex-math">f</span> 连续不得分，误用解对初值的连续可微性不得分。事实上本题实际应用的为课本定理 4.5。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>未指出由于解对初值的可微性从而可求导不扣分，实际应当写明；仅方程形式写对得 7 分，方程形式写对且初值正确得 8 分，指出由于解的唯一性从而在 <span class="tex-math">\alpha = \alpha_0</span> 时 <span class="tex-math">\theta</span> 即为 <span class="tex-math">\varphi</span> 得 10 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>方法与参考解答类似，但实际证明过程出现漏洞得 5 分；第二问中方程写错但第三问方法可直接照搬至正确方程酌情扣分。使用其他方法但有严重错误不得分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>未明确指出由于 <span class="tex-math">u</span> 在初值处导数严格大于 <span class="tex-math">0</span> 从而 <span class="tex-math">u(1, \alpha_0) &gt; 0</span> 得 2 分。</p>
</dd>
</dl>
</dd>
</dl>
</div>
