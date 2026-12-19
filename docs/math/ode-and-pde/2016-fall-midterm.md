---
title: "2016 年秋季学期微分方程 I 期中试卷（A 卷）"
---

# 2016 年秋季学期微分方程 I 期中试卷（A 卷）

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2016-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2016-fall-midterm/2016-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p>求解如下方程（10分） <span class="tex-math tex-display">\begin{cases}
u_t + u u_x = 0 \\
u|_{t=0} = x
\end{cases}</span></p>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p>求解如下方程（10分） <span class="tex-math tex-display">\begin{cases}
u_x + u_y + 2u = 2x + y \\
u|_{y=0} = x
\end{cases}</span></p>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p>求如下方程通解（35分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(x + \sqrt{t^2 + x^2})\,\mathrm{d}t - t\,\mathrm{d}x = 0</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">x\,\mathrm{d}t + (t^2 + t + x^2)\,\mathrm{d}x = 0</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">x'' - 2x' - 15x = 1 + (t - 1)\mathrm{e}^{5t}</span>.</p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>求解如下线性微分方程组的初值问题（20分） <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = x \\[8pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = 2x + y - 2z \\[8pt]
\dfrac{\,\mathrm{d}z}{\,\mathrm{d}t} = 3x + 2y + z + \mathrm{e}^t \cos t \\[6pt]
x(0) = y(0) = z(0) = 1
\end{cases}</span></p>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 在 <span class="tex-math">[0, +\infty)</span> 上连续，且 <span class="tex-math">\lim\limits_{t \to +\infty} f(t) = 0</span>，证明：方程 <span class="tex-math">x' + 4x = f(t)</span> 的任一解 <span class="tex-math">x = x(t)</span> 均满足 <span class="tex-math">\lim\limits_{t \to +\infty} x(t) = 0</span>.（10分）</p>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>写出初值问题 <span class="tex-math">x' = 2t \cos t + x^2, x(0) = 0</span> 的皮卡逼近序列 <span class="tex-math">\varphi_1(t), \varphi_2(t), \varphi_3(t)</span>，并讨论解的存在区间.（10分）</p>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<p>叙述微分方程组解的稳定性和渐近稳定性的定义，并用李雅普诺夫直接方法讨论线性微分方程组 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = x + y \\[8pt]
\dfrac{\,\mathrm{d}y}{\,\mathrm{d}t} = -2x
\end{cases}</span> 零解的稳定性.（10分）</p>
</dd>
<dt><span><strong>八、</strong></span></dt>
<dd>
<p>（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求边值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}^2 y}{\,\mathrm{d}t^2} + \lambda y = 0, \quad 0 \le t \le 1 \\[6pt]
y(0) = y(1) = 0
\end{cases}</span> 的特征值及特征函数.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求所有的 <span class="tex-math">a \in \mathbb{R}</span>，使得边值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}^2 y}{\,\mathrm{d}t^2} + \pi^2 y = t + a, \quad 0 \le t \le 1 \\[6pt]
y(0) = y(1) = 0
\end{cases}</span> 有解. 对于这样的 <span class="tex-math">a</span>，该边值问题的解是否唯一？</p>
</dd>
</dl>
</dd>
<dt><span><strong>九、</strong></span></dt>
<dd>
<p>设初值问题 <span class="tex-math">\dfrac{\,\mathrm{d}x}{\,\mathrm{d}t} = f(x), x(0) = x_0</span> 的解 <span class="tex-math">x = \varphi(t; x_0)</span> 在 <span class="tex-math">[0, +\infty)</span> 上存在，其中 <span class="tex-math">f(x)</span> 在实数轴上连续可微.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论 <span class="tex-math">\varphi(t; x_0)</span> 关于 <span class="tex-math">(t, x_0)</span> 的连续性.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若给定 <span class="tex-math">x_0</span> 且对任意自然数 <span class="tex-math">k</span> 成立 <span class="tex-math">|\varphi(k; x_0) - x_0| &lt; M</span>，其中 <span class="tex-math">M &gt; 0</span> 为常数. 证明：<span class="tex-math">\varphi(t; x_0)</span> 在 <span class="tex-math">[0, +\infty)</span> 上有界.</p>
</dd>
</dl>
</dd>
<dt><span><strong>十、</strong></span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 为有界光滑区域，<span class="tex-math">b_i(x) \in C(\bar{\Omega}), i = 1, 2</span>. 设 <span class="tex-math">u \in C^2(\Omega) \cap C(\bar{\Omega})</span> 为方程 <span class="tex-math">\Delta u + \sum\limits_{i=1}^2 b_i(x)\dfrac{\partial u}{\partial x_i} = 0</span> 的解. 求证：<span class="tex-math">\max\limits_{\Omega} u = \max\limits_{\partial\Omega} u</span>.（10分）</p>
<p><span class="exam-errata">（勘误：严谨表述应为 <span class="tex-math">\max_{\bar{\Omega}} u = \max_{\partial\Omega} u</span>（或 <span class="tex-math">\sup_{\Omega} u = \max_{\partial\Omega} u</span>）。）</span></p>
</dd>
</dl>
</div>
