---
title: "2015 年春季学期数学物理方程（A）期末试卷参考解答"
---

# 2015 年春季学期数学物理方程（A）期末试卷参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2015-spring-final-a) / **答案** / [试题+答案](/math/equations-of-mathematical-physics/2015-spring-final-a-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2015-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2015-spring-final-a/2015-spring-final-a.tex)

</div>

### 一、（15 分）

<div class="exam-body" v-pre>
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
<p><span class="tex-math">Z(\theta) = P_4(\cos\theta)</span>，<span class="tex-math">Z\!\left(\dfrac{\pi}{2}\right) = \dfrac{3}{8}</span>。</p>
</div>
