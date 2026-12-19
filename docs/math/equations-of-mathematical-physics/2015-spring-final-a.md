---
title: "2015 年春季学期数学物理方程（A）期末试卷"
---

# 2015 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2015-spring-final-a-answers) / [试题+答案](/math/equations-of-mathematical-physics/2015-spring-final-a-with-answers) · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2015-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2015-spring-final-a/2015-spring-final-a.tex)

</div>

### 一、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a \ne b</span> 为实常数，考察二阶线性齐次方程： <span class="tex-math tex-display">u_{xx} - (a + b)u_{xy} + ab u_{yy} = 0, \quad (-\infty &lt; x, y &lt; +\infty).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试判断方程的类型（椭圆/双曲线/抛物线）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试将该方程化成标准型。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求出该方程的解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求出该方程满足的条件：<span class="tex-math">u(x, -ax) = \varphi(x)</span>，<span class="tex-math">u(x, -bx) = \psi(x)</span> 的特解，其中 <span class="tex-math">\varphi(0) = \psi(0)</span>。</p>
</dd>
</dl>
</div>

### 二、（10 分）

<div class="exam-body" v-pre>
<p>考察一阶线性非齐次方程： <span class="tex-math tex-display">\frac{\partial u}{\partial x} + 2x\frac{\partial u}{\partial y} = y, \quad (-\infty &lt; x, y &lt; +\infty).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出此方程的特征线。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求出此方程满足条件 <span class="tex-math">u(0, y) = 1 + y^2</span> 的解。</p>
</dd>
</dl>
</div>

### 三、（20 分）

<div class="exam-body" v-pre>
<p>考察定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = 4\dfrac{\partial^2 u}{\partial x^2} + f(t, x), &amp; (0 &lt; x &lt; \pi,\ t &gt; 0), \\[6pt]
u\big|_{x=0} = 0,\quad u\big|_{x=\pi} = 0, \\[4pt]
u\big|_{t=0} = \varphi(x),\quad u_t\big|_{t=0} = \psi(x).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t, x) = 0</span> 时，求此定解问题的解 <span class="tex-math">u_1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t, x) = \sin 2x \sin \omega t</span>（其中 <span class="tex-math">\omega \ne 4</span>），<span class="tex-math">\varphi(x) = 0</span>，<span class="tex-math">\psi(x) = 0</span> 时，求此定解问题的解 <span class="tex-math">u_2</span> 以及 <span class="tex-math">\lim\limits_{\omega \to 4} u_2(x, t, \omega)</span> 的值。</p>
</dd>
</dl>
</div>

### 四、（20 分）

<div class="exam-body" v-pre>
<p>考察定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r &lt; a,\ 0 &lt; \theta &lt; 2\pi,\ 0 &lt; z &lt; h), \\
u\big|_{r=a} = 0, \\
u\big|_{z=0} = g_1(r, \theta),\quad u\big|_{z=h} = g_2(r, \theta).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">g_1(r, \theta) = 0</span>，<span class="tex-math">g_2(r, \theta) = f(r)</span> 时，求此定解问题的解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">g_1(r, \theta) = \varphi(r, \theta)</span>，<span class="tex-math">g_2(r, \theta) = \psi(r, \theta)</span> 时，可作分离变量：<span class="tex-math">u = R(r)\Theta(\theta)Z(z)</span>，分别求出 <span class="tex-math">R, \Theta, Z</span> 满足的常微分方程，并写出此时与定解问题相应的固有值问题。</p>
</dd>
</dl>
</div>

### 五、（15 分）

<div class="exam-body" v-pre>
<p>考察初值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = \Delta_3 u + 3u + f(t, x, y, z), &amp; (t &gt; 0,\ -\infty &lt; x, y, z &lt; +\infty), \\[6pt]
u\big|_{t=0} = \varphi(x, y, z).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出此问题的基本解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t, x, y, z) = 0</span>，<span class="tex-math">\varphi(x, y, z) = \mathrm{e}^{-(x^2 + y^2 + z^2)}</span> 时，求此问题的解。</p>
</dd>
</dl>
</div>

### 六、（15 分）

<div class="exam-body" v-pre>
<p>已知右半平面区域 <span class="tex-math">S = \{(x, y) \mid x &gt; 0,\ -\infty &lt; y &lt; +\infty\}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出 <span class="tex-math">S</span> 内 Poisson 方程第一边值问题的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + 25u_{yy} = 0, &amp; (x &gt; 0,\ -\infty &lt; y &lt; +\infty), \\
u\big|_{x=0} = \varphi(y).
\end{cases}</span></p>
</dd>
</dl>
</div>

### 七、（5 分）

<div class="exam-body" v-pre>
<p>求方程：<span class="tex-math">Z'(\theta) + \cot\theta\, Z(\theta) + 20Z(\theta) = 0</span>，<span class="tex-math">(0 &lt; \theta &lt; \frac{\pi}{2})</span><span class="exam-errata">（勘误：原文方程疑误，结合参考答案应为 Legendre 方程 <span class="tex-math">Z''(\theta) + \cot\theta\, Z'(\theta) + 20Z(\theta) = 0</span>）</span>满足条件 <span class="tex-math">Z(0) = 1</span> 的解 <span class="tex-math">Z(\theta)</span>，并求 <span class="tex-math">Z\!\left(\frac{\pi}{2}\right)</span>。</p>
</div>
