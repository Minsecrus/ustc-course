---
title: "2015 年春季学期数学物理方程（A）期末试卷及参考解答"
---

# 2015 年春季学期数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2015-spring-final-a) / [答案](/math/equations-of-mathematical-physics/2015-spring-final-a-answers) / **试题+答案** · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2015-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2015-spring-final-a/2015-spring-final-a.tex)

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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\Delta = (a + b)^2 - 4ab = (a - b)^2 &gt; 0</span>（<span class="tex-math">a \ne b</span>），它为双曲型方程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>代换 <span class="tex-math">\xi = y + ax</span>，<span class="tex-math">\eta = y + bx</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">u(x, y) = f(y + ax) + g(y + bx)</span>，<span class="tex-math">f, g \in C^2(\mathbb{R})</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">u(x, y) = \psi\!\left(\dfrac{y + ax}{a - b}\right) + \varphi\!\left(\dfrac{y + bx}{b - a}\right) - \varphi(0)</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>特征线方程：<span class="tex-math">\dfrac{\mathrm{d}x}{x} = \dfrac{\mathrm{d}y}{2x}</span><span class="exam-errata">（勘误：原文左端分母写作 <span class="tex-math">x</span>，应为 <span class="tex-math">\frac{\mathrm{d}x}{1} = \frac{\mathrm{d}y}{2x}</span>）</span>，解得特征线 <span class="tex-math">y = x^2 + c</span>，<span class="tex-math">c \in \mathbb{R}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">u(x, y) = x^4 - \dfrac{2}{3}x^3 + xy - 2x^2 y + y^2 + 1</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle u_1(t, x) = \sum_{n=1}^{\infty} (A_n \cos 2nt + B_n \sin 2nt)\sin nx\,\mathrm{d}x</span><span class="exam-errata">（勘误：原文末尾多出 <span class="tex-math">\mathrm{d}x</span>）</span>，</p>
<p>其中 <span class="tex-math">\displaystyle A_n = \frac{2}{\pi}\int_0^{\pi} \varphi(x)\sin nx\,\mathrm{d}x</span>，<span class="tex-math">\displaystyle B_n = \frac{1}{n\pi}\int_0^{\pi} \psi(x)\sin nx\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle u_2(t, x) = \frac{1}{16 - \omega^2}\left(\sin \omega t - \frac{\omega}{4}\sin 4t\right)\sin 2x</span>，</p>
<p><span class="tex-math">\displaystyle \lim_{\omega \to 4} u_2(t, x, \omega) = \frac{1}{8}\left(\frac{1}{4}\sin 4t - t\cos 4t\right)\sin 2x</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle u(r, z) = \sum_{n=1}^{+\infty} (A_n \cosh \omega_{1n} z + B_n \sinh \omega_{1n} z\, J_0(\omega_{1n} r)</span><span class="exam-errata">（勘误：原文在 <span class="tex-math">\sinh \omega_{1n} z</span> 后漏写右括号）</span>，</p>
<p><span class="tex-math">\displaystyle A_n = 0</span>，<span class="tex-math">\displaystyle B_n = \frac{2\int_0^a f(r) J_0(\omega_{1n} r) r\,\mathrm{d}r}{a^2 \sinh \omega_{1n} h\, J_1^2(\omega_{1n} a)}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\Theta'' + \mu^2 \Theta = 0, &amp; (0 \le \theta \le 2\pi), \\
\Theta(\theta + 2\pi) = \Theta(\theta),
\end{cases}
\quad\text{和}\quad
\begin{cases}
R'' + \dfrac{1}{r}R' + \left(\lambda - \dfrac{\mu^2}{r^2}\right)R = 0, \\[6pt]
|R(0)| &lt; +\infty,\quad R(a) = 0.
\end{cases}</span> <span class="exam-note">（注：原参考答案仅列出 <span class="tex-math">\Theta</span> 与 <span class="tex-math">R</span> 的固有值问题，未写出 <span class="tex-math">Z</span> 满足的常微分方程 <span class="tex-math">Z'' - \lambda Z = 0</span> 及周期导数条件 <span class="tex-math">\Theta'(\theta + 2\pi) = \Theta'(\theta)</span>。）</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle U(t, x, y, z) = \left(\frac{1}{2\sqrt{\pi t}}\right)^3 \mathrm{e}^{-\frac{x^2 + y^2 + z^2}{4t} + 3t}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle u(t, x, y, z) = \frac{1}{(1 + 4t)^{\frac{2}{3}}} \mathrm{e}^{3t - \frac{1}{1 + 4t}(x^2 + y^2 + z^2)}</span><span class="exam-errata">（勘误：原文分母指数写作 <span class="tex-math">\frac{2}{3}</span>，应为 <span class="tex-math">\frac{3}{2}</span>）</span>。</p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle G = \frac{1}{4\pi}\ln\frac{(x + \xi)^2 + (y - \eta)^2}{(x - \xi)^2 + (y - \eta)^2}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle u(x, y) = \frac{5x}{\pi}\int_{-\infty}^{+\infty} \left(\frac{\varphi(\eta)}{(y - \eta)^2 + 25x^2}\right)\,\mathrm{d}\eta</span>。</p>
</dd>
</dl>
</div>

### 七、（5 分）

<div class="exam-body" v-pre>
<p>求方程：<span class="tex-math">Z'(\theta) + \cot\theta\, Z(\theta) + 20Z(\theta) = 0</span>，<span class="tex-math">(0 &lt; \theta &lt; \frac{\pi}{2})</span><span class="exam-errata">（勘误：原文方程疑误，结合参考答案应为 Legendre 方程 <span class="tex-math">Z''(\theta) + \cot\theta\, Z'(\theta) + 20Z(\theta) = 0</span>）</span>满足条件 <span class="tex-math">Z(0) = 1</span> 的解 <span class="tex-math">Z(\theta)</span>，并求 <span class="tex-math">Z\!\left(\frac{\pi}{2}\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">Z(\theta) = P_4(\cos\theta)</span>，<span class="tex-math">Z\!\left(\dfrac{\pi}{2}\right) = \dfrac{3}{8}</span>。</p>
</div>
