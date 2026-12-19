---
title: "2003 年春季学期数学物理方程期末试卷"
---

# 2003 年春季学期数学物理方程期末试卷

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2003-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2003-spring-final/2003-spring-final.tex)

</div>

## 一、（20 分）解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = a^2 \dfrac{\partial^2 u}{\partial x^2}, &amp; (0 &lt; x &lt; l,\; t &gt; 0), \\[8pt]
u\big|_{t=0} = 0, &amp; \dfrac{\partial u}{\partial t}\Big|_{t=0} = \sin \dfrac{\pi}{l} x + \sin \dfrac{2\pi}{l} x, \\[8pt]
u\big|_{x=0} = 0, &amp; u\big|_{x=l} = 0.
\end{cases}</span></p>
</div>

## 二、（20 分）解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \left(\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2}\right) - u, &amp; (r = \sqrt{x^2 + y^2} &lt; 1,\; t &gt; 0), \\[8pt]
u\big|_{t=0} = x^2 + y^2, \\[6pt]
u\big|_{r=1} = \mathrm{e}^{-t}.
\end{cases}</span></p>
</div>

## 三、（15 分）用 Laplace 变换求解

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x \partial y} + c^2 u = 0, &amp; (x &gt; 0,\; y &gt; 0), \quad c &gt; 0 \text{ 为常数，} \\[8pt]
u\big|_{x=0} = y, \\[6pt]
u\big|_{y=0} = 0.
\end{cases}</span></p>
</div>

## 四、（10 分）求边值问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 G}{\partial x^2} + \dfrac{\partial^2 G}{\partial y^2} = \delta(x - \xi, y - \eta), &amp; (0 &lt; x, \xi &lt; +\infty,\; 0 &lt; y, \eta &lt; +\infty), \\[8pt]
G\big|_{x=0} = 0, &amp; G\big|_{y=0} = 0
\end{cases}</span> 的解 <span class="tex-math">G(x, y; \xi, \eta)</span>。</p>
</div>

## 五、（20 分）现有初值问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = 9 \dfrac{\partial^2 u}{\partial x^2} + 4 \dfrac{\partial^2 u}{\partial y^2} + 2 \dfrac{\partial u}{\partial x} + \dfrac{\partial u}{\partial y} - u + f(t, x, y), &amp; ((x, y) \in \mathbb{R}^2,\; t &gt; 0), \\[8pt]
u\big|_{t=0} = \phi(x, y),
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求此初值问题的基本解 <span class="tex-math">U(t, x, y)</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用此基本解写出上述初始问题解的积分表达式。</p>
</dd>
</dl>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L[u] = x^2 \dfrac{\partial^2 u}{\partial x^2} - y^2 \dfrac{\partial^2 u}{\partial y^2}</span>，<span class="tex-math">xy \neq 0</span>，试</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出方程 <span class="tex-math">L[u] = 0</span> 的特征曲线族 <span class="tex-math">\phi(x, y) = c_1</span>，<span class="tex-math">\psi(x, y) = c_2</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在区域 <span class="tex-math">x &gt; 0, y &gt; 0</span> 内求方程 <span class="tex-math">L[u] = 0</span> 的通解；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求定解问题 <span class="tex-math tex-display">\begin{cases}
L[u] = 0, &amp; (x &gt; 0,\; xy &gt; 1,\; y &gt; x), \\[6pt]
u\big|_{xy=1} = \dfrac{1}{x^2}, \\[8pt]
u\big|_{y=x^2} = x^2.
\end{cases}</span></p>
</dd>
</dl>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在柱坐标 <span class="tex-math">(r, \theta, z)</span> 下， <span class="tex-math tex-display">\Delta_3 u = \frac{\partial^2 u}{\partial r^2} + \frac{1}{r} \frac{\partial u}{\partial r} + \frac{1}{r^2} \frac{\partial^2 u}{\partial \theta^2} + \frac{\partial^2 u}{\partial z^2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在球坐标 <span class="tex-math">(r, \theta, \phi)</span> 下， <span class="tex-math tex-display">\Delta_3 u = \frac{\partial^2 u}{\partial r^2} + \frac{2}{r} \frac{\partial u}{\partial r} + \frac{1}{r^2} \left[\frac{1}{\sin\theta} \frac{\partial}{\partial\theta} \left(\sin\theta \frac{\partial u}{\partial\theta}\right) + \frac{1}{\sin^2\theta} \frac{\partial^2 u}{\partial\phi^2}\right].</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 阶 Bessel 方程 <span class="tex-math">x^2 y'' + xy' + (x^2 - \nu^2)y = 0</span>，在 <span class="tex-math">0 &lt; x &lt; +\infty</span> 上的基础解组为 <span class="tex-math">J_\nu(x), N_\nu(x)</span>，其中 <span class="tex-math tex-display">J_\nu(x) = \sum_{l=0}^{+\infty} (-1)^k \frac{1}{k! \Gamma(k + \nu + 1)} \left(\frac{x}{2}\right)^{2k + \nu}.</span> <span class="exam-errata">（勘误：求和下限原文写作 <span class="tex-math">l=0</span>，与通项指标 <span class="tex-math">k</span> 不一致，应为 <span class="tex-math">k=0</span>。）</span></p>
</dd>
</dl>
</div>
