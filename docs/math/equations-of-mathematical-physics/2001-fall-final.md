---
title: "2001 年秋季学期数学物理方程期末试卷"
---

# 2001 年秋季学期数学物理方程期末试卷

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2001-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2001-fall-final/2001-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：前七题中选做六题，第八题必做。试卷中 <span class="tex-math">a &gt; 0</span> 是常数。）</span></p>
</div>

## 一、（15 分）解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = a^2 \dfrac{\partial^2 u}{\partial x^2} + 2x, &amp; (t &gt; 0,\; -\infty &lt; x &lt; \infty), \\[8pt]
u(t, x)\big|_{t=0} = 0, &amp; \dfrac{\partial u}{\partial t}\Big|_{t=0} = 3x^2.
\end{cases}</span></p>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>线性偏微分算子 <span class="tex-math">L = \dfrac{\partial^2}{\partial x^2} - \dfrac{\partial^2}{\partial x \partial y} - 2\dfrac{\partial^2}{\partial y^2}</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求方程 <span class="tex-math">L[u] = 0</span> 的通解；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
L[u] = 0, &amp; (y &gt; 0,\; -\infty &lt; x &lt; +\infty), \\[6pt]
u(x, y)\big|_{y=0} = \sin x, &amp; \dfrac{\partial}{\partial y}\Big|_{y=0} = 0.
\end{cases}</span> <span class="exam-errata">（勘误：第二式原文漏写 <span class="tex-math">u</span>，应为 <span class="tex-math">\dfrac{\partial u}{\partial y}\Big|_{y=0} = 0</span>。）</span></p>
</dd>
</dl>
</div>

## 三、解定解问题（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \dfrac{\partial^2 u}{\partial x^2}, &amp; (t &gt; 0,\; 0 &lt; x &lt; l), \\[8pt]
u(t, x)\big|_{x=0} = \dfrac{\partial u}{\partial x}\Big|_{x=l} = 0, \\[8pt]
u(t, x)\big|_{t=0} = \phi(x), &amp; (\phi(0) = 0).
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \dfrac{\partial^2 u}{\partial x^2}, &amp; (t &gt; 0,\; 0 &lt; x &lt; l), \\[8pt]
u(t, x)\big|_{x=0} = u_0, &amp; \dfrac{\partial u}{\partial x}\Big|_{x=l} = \dfrac{q_0}{k}, \\[8pt]
u(t, x)\big|_{t=0} = u_0.
\end{cases}</span> 其中 <span class="tex-math">u_0, q_0, k</span> 为常数。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求解 Laplace 方程的边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, &amp; (r = \sqrt{x^2 + y^2} &lt; 1), \\[6pt]
\dfrac{\partial u}{\partial r}\Big|_{r=1} = \cos^2 \theta - \sin^2 \theta.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果把边界条件改为 <span class="tex-math">\dfrac{\partial}{\partial r}\Big|_{r=1} = f(\theta)</span>，<span class="tex-math">f(\theta) = f(\theta + 2\pi)</span> 且有一阶连续导数及分段二阶连续导数，上述边值问题是否一定有解？为什么？<span class="exam-errata">（勘误：原文漏写 <span class="tex-math">u</span>，应为 <span class="tex-math">\dfrac{\partial u}{\partial r}\Big|_{r=1} = f(\theta)</span>。）</span></p>
</dd>
</dl>
</div>

## 五、（15 分）解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = a^2 \dfrac{\partial^2 u}{\partial x^2}, &amp; (t &gt; 0,\; x &gt; 0), \\[8pt]
\left(u - \dfrac{\partial u}{\partial x}\right)\Big|_{x=0} = 0, \\[8pt]
u(t, x)\big|_{t=0} = 1, &amp; \dfrac{\partial u}{\partial t}\Big|_{t=0} = 0.
\end{cases}</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 G}{\partial x^2} + \dfrac{\partial^2 G}{\partial y^2} = -\delta(x - \xi, y - \eta), &amp; (x &gt; 0,\; \xi &lt; +\infty;\; y &gt; 0,\; \eta &lt; +\infty), \\[8pt]
G(x, y; \xi, \eta)\big|_{x=0} = G(x, y; \xi, \eta)\big|_{y=0} = 0.
\end{cases}</span> <span class="exam-errata">（勘误：定义域原文写作 <span class="tex-math">(x &gt; 0, \xi &lt; +\infty;\; y &gt; 0, \eta &lt; +\infty)</span>，疑为 <span class="tex-math">(0 &lt; x, \xi &lt; +\infty;\; 0 &lt; y, \eta &lt; +\infty)</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用 1) 中的 <span class="tex-math">G(x, y; \xi, \eta)</span> 写出定解问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} = 0, &amp; (x &gt; 0;\; y &gt; 0), \\[8pt]
u(x, y)\big|_{x=0} = \phi(y), &amp; u(x, y)\big|_{y=0} = \psi(x). \quad (\phi(0) = \psi(0))
\end{cases}</span> 解的积分公式。</p>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>求初值问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \Delta_2 u + b_1 \dfrac{\partial u}{\partial x} + b_2 \dfrac{\partial u}{\partial y} + cu + f(t, x, y), &amp; (t &gt; 0,\; -\infty &lt; x, y &lt; +\infty), \\[8pt]
u(t, x, y)\big|_{t=0} = \phi(x, y).
\end{cases}</span> 的基本解，并利用基本解写出此定解问题解的积分公式（<span class="tex-math">b_1, b_2, c</span> 是常数）。</p>
</div>

## 八、（10 分）用分离变量法求解边值问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + x \dfrac{\partial}{\partial x}\left(x \dfrac{\partial}{\partial x}\right) = 0, &amp; (1 &lt; x &lt; \mathrm{e},\; 0 &lt; y &lt; 1,\; 0 &lt; z &lt; +\infty), \\[8pt]
u(x, y, z)\big|_{x=1} = u(x, y, z)\big|_{x=\mathrm{e}} = 0, \\[6pt]
\dfrac{\partial u}{\partial y}\Big|_{y=0} = \dfrac{\partial u}{\partial y}\Big|_{y=1} = 0, \\[8pt]
\left(u - \dfrac{\partial}{\partial z}\right)\Big|_{z=0} = \psi(x, y), &amp; \text{且 } z \to \infty \text{ 时，} u(x, y, z) \text{ 有界。}
\end{cases}</span> <span class="exam-errata">（勘误：第一式第一项原文写作 <span class="tex-math">\dfrac{\partial^2 u}{\partial x^2}</span>，结合区域与边界条件疑为 <span class="tex-math">\dfrac{\partial^2 u}{\partial z^2}</span>；第三项原文漏写 <span class="tex-math">u</span>，疑为 <span class="tex-math">x\dfrac{\partial}{\partial x}\!\left(x\dfrac{\partial u}{\partial x}\right)</span>。第四式原文漏写 <span class="tex-math">u</span>，应为 <span class="tex-math">\left(u - \dfrac{\partial u}{\partial z}\right)\Big|_{z=0} = \psi(x, y)</span>。）</span></p>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\int_0^{+\infty} \mathrm{e}^{-a^2 x^2} \cos bx \,\mathrm{d}x = \frac{\sqrt{\pi}}{2a} \mathrm{e}^{-\frac{b^2}{4a^2}}; \quad
L\left[\frac{1}{\sqrt{\pi t}} \mathrm{e}^{-\frac{a^2}{4t}}\right] = \frac{\mathrm{e}^{-a\sqrt{p}}}{\sqrt{p}}; \quad
L[l^n] = \frac{n!}{p^{n+1}}, \; n = 0, 1, 2, 3, \cdots;</span> <span class="tex-math tex-display">L[\mathrm{e}^{\lambda t} f(t)] = \bar{f}(p - \lambda); \quad
L[f(t - \tau)] = \mathrm{e}^{-p\tau} \bar{f}(p), \quad \text{其中 } \bar{f}(p) = L[f(t)].</span> <span class="exam-errata">（勘误：第三式原文写作 <span class="tex-math">L[l^n]</span>，应为 <span class="tex-math">L[t^n]</span>。）</span></p>
</div>
