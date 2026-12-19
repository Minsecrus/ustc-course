---
title: "2002 年春季学期数学物理方程期末试卷"
---

# 2002 年春季学期数学物理方程期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2002-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2002-spring-final/2002-spring-final.tex)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用镜像法写出上半圆 <span class="tex-math">(x^2 + y^2 &lt; a^2,\; y &gt; 0)</span> 内场位方程第一边值问题的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用达朗贝尔公式求出一维波动方程初值问题的基本解。</p>
</dd>
</dl>
</div>

## 二、（45 分）解下列定解问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, &amp; (r &lt; 1,\; 0 &lt; \phi &lt; \pi/4), \\[6pt]
u\big|_{\phi=0} = \dfrac{\partial u}{\partial \phi}\Big|_{\phi=\pi/4} = 0, \\[8pt]
u\big|_{r=1} = \sin 2\phi + \sin 6\phi.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r \neq 1), \\[6pt]
u\big|_{r=1} = f(\theta), \\[6pt]
\lim\limits_{r \to \infty} u = 0.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \dfrac{\partial^2 u}{\partial x^2}, &amp; (t &gt; 0,\; -\infty &lt; x &lt; \infty), \\[8pt]
\dfrac{\partial u}{\partial x}\Big|_{x=0} = q(t), &amp; u\big|_{t=0} = 0, \\[8pt]
u_x(t, \infty) = u(t, \infty) = 0.
\end{cases}</span> <span class="exam-errata">（勘误：结合边界条件 <span class="tex-math">x = 0</span> 与 <span class="tex-math">x \to \infty</span>，定义域原文 <span class="tex-math">-\infty &lt; x &lt; \infty</span> 疑为 <span class="tex-math">0 &lt; x &lt; \infty</span>。）</span></p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>解定解问题 <span class="tex-math">(G = G(t, x; \xi))</span> <span class="tex-math tex-display">\begin{cases}
G_{tt} = a^2 G_{xx} + \delta(x - \xi), &amp; (0 &lt; t,\; 0 &lt; x &lt; l,\; 0 &lt; \xi &lt; l), \\[6pt]
G\big|_{x=0} = G\big|_{x=l} = 0, \\[6pt]
G\big|_{t=0} = 0, &amp; G_t\big|_{t=0} = 0.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用 1) 得到的 <span class="tex-math">G(t, x; \xi)</span>，写出定解问题 <span class="tex-math tex-display">\begin{cases}
u_{tt} = a^2 u_{xx} + f(x), &amp; (t &gt; 0,\; 0 &lt; x &lt; l), \\[6pt]
u\big|_{x=0} = u\big|_{x=l} = 0, \\[6pt]
u\big|_{t=0} = 0, &amp; u_t\big|_{t=0} = 0
\end{cases}</span> 的解。</p>
</dd>
</dl>
</div>

## 四、（15 分）（任选一题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">G(x, y, z; \xi, \eta, \zeta)</span> 为场位方程第三边值问题的 Green 函数，即定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 G = -\delta(x - \xi, y - \eta, z - \zeta), &amp; ((x, y, z) \in V,\; (\xi, \eta, \zeta) \in V), \\[6pt]
\left(\alpha G + \beta \dfrac{\partial G}{\partial n}\right)\Big|_S = 0, &amp; \alpha, \beta \text{ 是任意常数，} S \text{ 是 } V \text{ 的边界}
\end{cases}</span> 的解，试利用第二 Green 公式，推出定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; ((x, y, z) \in V), \\[6pt]
\left(\alpha u + \beta \dfrac{\partial u}{\partial n}\right)\Big|_S = \phi(x, y, z), &amp; \alpha, \beta \text{ 是任意常数，} S \text{ 是 } V \text{ 的边界}
\end{cases}</span> 的解的积分表达式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用积分变换求出三维波动方程初值问题的基本解。</p>
</dd>
</dl>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">u(x, y, z)</span> 和 <span class="tex-math">v(x, y, z)</span> 在区域 <span class="tex-math">V</span> 及边界曲面 <span class="tex-math">S</span> 上有一阶连续偏导数，在 <span class="tex-math">V</span> 内有二阶连续偏导数，则有 <span class="tex-math tex-display">\iiint_V (u \Delta v - v \Delta u) \,\mathrm{d}V = \iint_S \left(u \frac{\partial v}{\partial n} - v \frac{\partial u}{\partial v}\right) \,\mathrm{d}S.</span> <span class="exam-errata">（勘误：右端第二项原文写作 <span class="tex-math">\dfrac{\partial u}{\partial v}</span>，应为 <span class="tex-math">\dfrac{\partial u}{\partial n}</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">L[f(t - \tau)] = \mathrm{e}^{-p\tau} L[f(t)], \quad L\left[\frac{1}{\sqrt{\pi t}} \mathrm{e}^{-\frac{a^2}{4t}}\right] = \frac{\mathrm{e}^{-a\sqrt{p}}}{\sqrt{p}}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_{-\infty}^{+\infty} \mathrm{e}^{a\lambda - \beta^2 \lambda^2} \,\mathrm{d}\lambda = \frac{\sqrt{\pi}}{\beta} \mathrm{e}^{\frac{a^2}{4\beta^2}}, \quad \beta \neq 0.</span> <span class="exam-errata">（勘误：原文条件为 <span class="tex-math">\beta \neq 0</span>，对实数 <span class="tex-math">\beta</span> 应为 <span class="tex-math">\beta &gt; 0</span>（否则右端分母应取 <span class="tex-math">|\beta|</span>）。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_0^{+\infty} \mathrm{e}^{-a^2 x^2} \cos bx \,\mathrm{d}x = \frac{\sqrt{\pi}}{2a} \mathrm{e}^{-\frac{b^2}{4a^2}}.</span></p>
</dd>
</dl>
</div>
