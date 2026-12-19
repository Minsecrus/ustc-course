---
title: "2025 年春季学期数学物理方程（A）期末试卷"
---

# 2025 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2025-spring-final-a-answers) / [试题+答案](/math/equations-of-mathematical-physics/2025-spring-final-a-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2025-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2025-spring-final-a/2025-spring-final-a.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{xx} - 2u_{xy} - 15u_{yy} = 0,\\
u(x,0) = 50 + \cos 2x,\quad u_y(x,0) = 0.
\end{cases}</span></p>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0, &amp; (0 &lt; x &lt; 13)\\
y(0) = 0,\quad y'(13) = 0.
\end{cases}</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
-xu_t + xu_y + 2yu_y + u = 3x + t, &amp; (\text{其中 } x &gt; 0,\ y &gt; 0)\\
u|_{t=0} = \sin(5x + y).
\end{cases}</span> <span class="exam-errata">（勘误：原卷方程第二项印作 <span class="tex-math">xu_y</span>，结合参考解答特征方程应为 <span class="tex-math">xu_x</span>，即 <span class="tex-math">-xu_t + xu_x + 2yu_y + u = 3x + t</span>）</span></p>
</div>

## 四、（13 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + u + \delta(t-2)\delta(x-1), &amp; (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u(t,0) = u(t,5) = 0,\\
u(0,x) = 2\sin\dfrac{\pi}{5}x + 3\sin 5\pi x,\quad u_t(0,x) = 0.
\end{cases}</span></p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = \Delta_2 u, &amp; (t &gt; 0,\ r &lt; 1),\\
\left.\dfrac{\partial u}{\partial r}\right|_{r=1} = 0,\\
u|_{t=0} = (1 - r^2)(5 + 2\cos^2\theta).
\end{cases}</span> 其中 <span class="tex-math">(r,\theta)</span> 为极坐标。</p>
</div>

## 六、（13 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r &gt; 2)\\
u|_{r=2} = \cos^2\theta - 1,\\
u|_{r=+\infty} = 25.
\end{cases}</span></p>
</div>

## 七、（13 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + u_{yy} + 4u_y + 2u - 2y, &amp; (t &gt; 0,\ -\infty &lt; x, y &lt; +\infty)\\
u|_{t=0} = x + \mathrm{e}^{-3y}.
\end{cases}</span></p>
</div>

## 八、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）已知平面区域 <span class="tex-math">D_1 = \{(x,y) \mid y &lt; 0\}</span>，求 <span class="tex-math">D_1</span> 内 Poisson 方程第一边值问题的格林函数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）已知平面区域 <span class="tex-math">D_2 = \{(x,y) \mid y &lt; 4x + 2\}</span>，求解边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + 4u_{yy} = 0, &amp; (x,y) \in D_2\\
u = f(x), &amp; \text{当 } y = 4x + 2.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直角坐标系 <span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系 <span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>。球坐标系 <span class="tex-math tex-display">\Delta_3 u = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial u}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial u}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 u}{\partial\varphi^2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为：<span class="tex-math">N_{\nu 1n}^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a)</span>， <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a),\qquad
N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{aligned}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1},\\
2J_\nu' &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \dots</span>；递推公式： <span class="tex-math tex-display">\begin{aligned}
(1)\ &amp;(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0, &amp; (2)\ &amp;n P_n(x) - x P_n'(x) + P_{n-1}'(x) = 0,\\
(3)\ &amp;n P_{n-1}(x) - P_n'(x) + x P_{n-1}'(x) = 0, &amp; (4)\ &amp;P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x).
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题的解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">\text{空间区域：}\quad u(M) = \iiint\limits_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint\limits_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0,</span> <span class="tex-math tex-display">\text{平面区域：}\quad u(M) = \iint\limits_D f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \int\limits_l \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}l_0.</span></p>
</dd>
</dl>
</div>
