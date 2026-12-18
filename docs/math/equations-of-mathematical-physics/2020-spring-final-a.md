---
title: "2020 年春季学期数学物理方程（A）期末试卷"
---

# 2020 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/equations-of-mathematical-physics/2020-spring-final-a-answers) / [试题+答案](/math/equations-of-mathematical-physics/2020-spring-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final-a/2020-spring-final-a.tex) · [🗂️ 原合集（第 9-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/raw/mathphys-equations-a-collection-2015-2021.pdf)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{xx} + 3u_{xy} - 4u_{yy} = 0, \\
u(x,0) = \sin 3x,\quad u_y(x,0) = 2x.
\end{cases}</span></p>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>考虑如下形式的一阶线性方程：考虑如下形式的一阶线性方程：（原文如此） <span class="tex-math tex-display">\frac{\partial u}{\partial x} - y\frac{\partial u}{\partial y} = f(x,y)</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>在 <span class="tex-math">f(x,y) = 0</span> 时，求方程通解。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>在 <span class="tex-math">f(x,y) = xy</span> 时，求满足 <span class="tex-math">u(0,y) = y</span> 的特解。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数。 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 20) \\
y(0) = 0,\quad y'(20) = 0.
\end{cases}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} - 3u,\quad (t &gt; 0,\ 0 &lt; x &lt; 5) \\
u(t,0) = u(t,5) = 0, \\
u(0,x) = \varphi(x),\quad u_t(0,x) = 0.
\end{cases}</span></p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>考虑如下定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = a^2\Delta_3 u,\quad (t &gt; 0,\ x^2 + y^2 &lt; R^2,\ -\infty &lt; z &lt; +\infty) \\
u\big|_{x^2 + y^2 = R^2} = u_1, \\
u\big|_{t=0} = u_1 + R^2 - x^2 - y^2,
\end{cases}</span> 其中 <span class="tex-math">a, R, u_1</span> 均为给定的常数，且 <span class="tex-math">a &gt; 0,\ R &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">u_1 = 0</span> 时，求解上述定解问题。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">u_1 = 1</span> 时，求解上述定解问题。</p>
</dd>
</dl>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">(r,\theta,\varphi)</span> 为球坐标，考虑如下定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad r &lt; 2, \\
u\big|_{r=2} = f(\theta).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">f(\theta) = 1 + \cos^2\theta</span> 时，求解上述定解问题。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">f(\theta) = \begin{cases} 4, &amp; 0 \le \theta \le \alpha, \\ 0, &amp; \alpha &lt; \theta \le \pi \end{cases}</span> 时，求解上述定解问题。</p>
</dd>
</dl>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 20u_x + u,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty) \\
u\big|_{t=0} = \delta(x-2) + 3\mathrm{e}^{-x^2}.
\end{cases}</span></p>
</div>

## 八、（14 分）

<div class="exam-body" v-pre>
<p>已知空间区域 <span class="tex-math">V = \{(x,y,z) \mid x &gt; 0,\ y &gt; 0,\ -\infty &lt; z &lt; +\infty\}</span>，求 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数，并求解边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad (x,y,z) \in V \\
u = \begin{cases}
\varphi(x,z), &amp; \text{当 } y = 0,\ x \ge 0 \\
g(y,z), &amp; \text{当 } x = 0,\ y &gt; 0
\end{cases}
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为： <span class="tex-math tex-display">N_{\nu 1n}^2 = \frac{a^2}{2} J_{\nu+1}^2(\omega_{1n}a),</span> <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n}a),\qquad
N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n}a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{align*}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1}, \\
2 J'_\nu &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{align*}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n,\ n = 0, 1, 2, 3, \dots</span>；递推公式：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n P_n(x) - x P'_n(x) + P'_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n P_{n-1}(x) - P'_n(x) + x P'_{n-1}(x) = 0</span>，</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">P'_{n+1}(x) - P'_{n-1}(x) = (2n+1)P_n(x)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span></p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>由 <span class="tex-math">V</span> 内 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">u(M) = \iiint_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0.</span></p>
</dd>
</dl>
</div>
