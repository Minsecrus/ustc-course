---
title: "2024 年春季学期数学物理方程（A）期末试卷"
---

# 2024 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2024-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2024-spring-final-a/2024-spring-final-a.tex)

</div>

### 一（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} - 3u_{xy} + 2u_{yy} = 0, \\
u(x, 0) = 31 + \cos 2x, \quad u_y(x, 0) = 0.
\end{cases}</span></p>
</div>

### 二（13 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有函数： <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0, \quad 0 &lt; x &lt; 24, \\
y'(0) = 0, \quad y(24) = 0.
\end{cases}</span></p>
</div>

### 三（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t + 2t u_x + y u_y - u = xy, \\
u\big|_{t=0} = \cos(2x + y).
\end{cases}</span></p>
</div>

### 四（13 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} - 2u_x + \delta(t - 3)\delta(x - 1), \quad (t &gt; 0,\ 0 &lt; x &lt; 5), \\
u(t, 0) = u(t, 5) = 0, \\
u(0, x) = \mathrm{e}^{3x}, \quad u_t(0, x) = 0.
\end{cases}</span></p>
</div>

### 五（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{\partial^2 u}{\partial z^2} = 0, \quad (r &lt; 1,\ 0 &lt; z &lt; 6), \\[6pt]
|u(0, z)| &lt; +\infty, \quad \left.\dfrac{\partial u}{\partial r}\right|_{r=1} = 0, \\[6pt]
u\big|_{z=0} = 1 - r^2, \quad u\big|_{z=6} = 0.
\end{cases}</span></p>
</div>

### 六（13 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">(r, \theta, \varphi)</span> 为球坐标，求解定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, \quad \left(r &lt; 1,\ 0 \leqslant \theta &lt; \dfrac{\pi}{2},\ 0 \leqslant \varphi &lt; 2\pi\right), \\[6pt]
u\big|_{r=1} = 1 + \sin^2\theta \cos\theta, \\[4pt]
u\big|_{\theta=\frac{\pi}{2}} = 0.
\end{cases}</span></p>
</div>

### 七（13 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} - 3u_x - 9u - \mathrm{e}^{-2x}, \quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u\big|_{t=0} = x^2.
\end{cases}</span></p>
</div>

### 八（12 分）

<div class="exam-body" v-pre>
<p>已知区域 <span class="tex-math">V = \{(x, y, z) \mid x + y &gt; z\}</span>，求 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数。并求解边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (x, y, z) \in V, \\
u = \varphi(x, y), &amp; \text{when } x + y = z.
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直角坐标系： <span class="tex-math tex-display">\Delta u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} + \frac{\partial^2 u}{\partial z^2}</span> 柱坐标系： <span class="tex-math tex-display">\Delta u = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2} + \frac{\partial^2 u}{\partial z^2}</span> 球坐标系： <span class="tex-math tex-display">\Delta u = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial u}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial u}{\partial \theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 u}{\partial \varphi^2}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为： <span class="tex-math tex-display">N_{2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a), \qquad
N_{1n}^2 = \frac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a), \qquad
N_{3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a)</span> Bessel 函数的递推公式： <span class="tex-math tex-display">(x^\nu J_\nu)' = x^\nu J_{\nu-1}, \qquad
(x^{-\nu} J_\nu)' = -x^{-\nu} J_{\nu+1}, \qquad
2\nu J_\nu = J_{\nu-1} + J_{\nu+1}, \qquad
2x J_\nu' = J_{\nu-1} - J_{\nu+1}</span> <span class="exam-errata">（勘误：后两式疑有误，标准恒等式为 <span class="tex-math">2\nu J_\nu(x) = x(J_{\nu-1}(x) + J_{\nu+1}(x))</span> 与 <span class="tex-math">2J_\nu'(x) = J_{\nu-1}(x) - J_{\nu+1}(x)</span>。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式： <span class="tex-math tex-display">P_n(x) = \frac{1}{2^n n!}\frac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n, \qquad n = 0, 1, 2, 3, \ldots</span> 递推公式：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(n + 1)P_{n+1}(x) - (2n + 1)xP_n(x) + nP_{n-1}(x) = 0</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">nP_n(x) - xP_n'(x) + P_{n-1}'(x) = 0</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">nP_{n-1}(x) - P_{n-1}'(x) + xP_n'(x) = 0</span> <span class="exam-errata">（勘误：导数项下标疑写反，标准递推公式为 <span class="tex-math">nP_{n-1}(x) - P_n'(x) + xP_{n-1}'(x) = 0</span>。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">P_{n+1}'(x) - P_{n-1}'(x) = (2n + 1)P_n(x)</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{1}{\pi}\int_0^{\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda z\,\mathrm{d}\lambda = \frac{1}{2a\sqrt{\pi t}}\exp\left(-\frac{z^2}{4a^2 t}\right)</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题解 <span class="tex-math">u(M)</span> 的公式：</p>
<p>空间区域： <span class="tex-math tex-display">u(M) = \iiint_D f(M_0)G(M; M_0)\,\mathrm{d}M_0 - \iint_S \varphi(M_0)\frac{\partial G(M; M_0)}{\partial n_0}\,\mathrm{d}S_0</span> 平面区域： <span class="tex-math tex-display">u(M) = \iint_D f(M_0)G(M; M_0)\,\mathrm{d}\sigma_0 - \int_l \varphi(M_0)\frac{\partial G(M; M_0)}{\partial n_0}\,\mathrm{d}l_0</span></p>
</dd>
</dl>
</div>
