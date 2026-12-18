---
title: "2021 年春季学期数学物理方程（A）期末试卷"
---

# 2021 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/equations-of-mathematical-physics/2021-spring-final-a-answers) / [试题+答案](/math/equations-of-mathematical-physics/2021-spring-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-a.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2021-spring-final-a/2021-spring-final-a.tex) · [🗂️ 原合集（第 16-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/raw/mathphys-equations-a-collection-2015-2021.pdf)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值，固有函数。 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 21)\\
y(0) = 0,\quad y(21) = 0.
\end{cases}</span></p>
</div>

## 二、（16 分）

<div class="exam-body" v-pre>
<p>考虑如下形式定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} + f(t,x),\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u(0,x) = 2x^2,\quad u_t(0,x) = 3\cos x.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = 0</span> 时，求此问题的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = t^2 x + 5\sin 2t \sin x</span> 时，求此问题的解。</p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
x\dfrac{\partial u}{\partial x} - 3y\dfrac{\partial u}{\partial y} + u = 0,\\
u(1,y) = y + 3y^2.
\end{cases}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解混合问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} + \delta(t-3, x-2),\quad (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u(t,0) = u_x(t,5) = 0,\\
u(0,x) = \sin\dfrac{1}{2}\pi x + 3\sin\dfrac{3}{10}\pi x,\quad u_t(0,x) = 0.
\end{cases}</span></p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>利用分离变量求解以下边值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{\partial^2 u}{\partial z^2} = 0,\quad \left(r = \sqrt{x^2 + y^2} &lt; 2,\ 0 &lt; z &lt; 3\right)\\
u|_{r=2} = 0,\\
u|_{z=0} = 8 - 2r^2,\quad u|_{z=3} = 0.
\end{cases}</span></p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>已知以下形式初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx} + a^2 u_{yy} + b u_x + c u,\quad (t &gt; 0,\ -\infty &lt; x,y &lt; +\infty)\\
u|_{t=0} = \varphi(x) + g(x,y).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">a = b = c = 0</span>，<span class="tex-math">g(x,y) = 0</span> 时，设 <span class="tex-math">u</span> 不依赖于 <span class="tex-math">y</span>，求这时 <span class="tex-math">u = u(t,x)</span> 的解的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">a = 1</span>，<span class="tex-math">b = 3</span>，<span class="tex-math">c = 2</span>，<span class="tex-math">\varphi(x) = x</span>，<span class="tex-math">g(x,y) = 5\mathrm{e}^{-x^2 - y^2}</span> 时，求这时解 <span class="tex-math">u(t,x,y)</span>。</p>
</dd>
</dl>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标。 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad 1 &lt; r &lt; 3\\
u|_{r=1} = \cos 2\theta - 1,\\
u|_{r=3} = 21 + \cos\theta.
\end{cases}</span></p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>求解边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + 4u_{yy} = 0,\quad (x &gt; 3,\ y &gt; 0)\\
u = \begin{cases}
g(y), &amp; \text{当 } x = 3,\ y &gt; 0,\\
f(x), &amp; \text{当 } x \ge 3,\ y = 0.
\end{cases}
\end{cases}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，<br />
球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\left(\sin\theta\dfrac{\partial u}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial\varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为：<span class="tex-math">N_{\nu 1n}^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a)</span>， <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a),\qquad N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{aligned}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1},\\
2J_\nu' &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{aligned}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \ldots</span>；递推公式： <span class="tex-math tex-display">\begin{aligned}
1.\ &amp;(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0, &amp; 2.\ &amp;n P_n(x) - x P_n'(x) + P_{n-1}'(x) = 0,\\
3.\ &amp;n P_{n-1}(x) - P_n'(x) + x P_{n-1}'(x) = 0, &amp; 4.\ &amp;P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x).
\end{aligned}</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题的解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">\text{空间区域：}\quad u(M) = \iiint\limits_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint\limits_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0,</span> <span class="tex-math tex-display">\text{平面区域：}\quad u(M) = \iint\limits_D f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \int\limits_l \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}l_0.</span></p>
</dd>
</dl>
</div>
