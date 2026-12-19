---
title: "2008 年春季学期数学物理方程（A）期末试卷"
---

# 2008 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2008-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2008-spring-final-a/2008-spring-final-a.tex)

</div>

## 一（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u = u(t, x)</span>，求解以下定解问题：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
u_{tx} = x, &amp; (t &gt; 0,\ x &gt; 0), \\
u(0, x) = 1 + \sin x,\ u(t, 0) = 1.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = 9 u_{xx}, &amp; (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0, x) = \cos x,\ u_t(0, x) = x^2.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 二（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
2\dfrac{\partial u}{\partial x} + \dfrac{\partial u}{\partial y} + \dfrac{\partial u}{\partial z} = 0, \\[8pt]
u|_{x=0} = y^2 - z.
\end{cases}</span></p>
</div>

## 三（14 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4 u_{xx}, &amp; (t &gt; 0,\ 0 &lt; x &lt; 2), \\
u(t, 0) = u(t, 2) = 0, \\
u(0, x) = \delta(x - 1).
\end{cases}</span></p>
</div>

## 四（10 分）

<div class="exam-body" v-pre>
<p>求解以下固有值问题（计算结果中要明确指出固有值和固有函数）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
[(1 - x^2) y']' + \lambda y = 0, &amp; (0 &lt; x &lt; 1), \\
y(0) = 0,\ |y(1)| &lt; +\infty.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\Delta_2 u + \lambda u = 0, &amp; (0 &lt; x &lt; 1,\ 0 &lt; y &lt; 2), \\
\left.\dfrac{\partial u}{\partial x}\right|_{x=0} = u|_{x=1} = u|_{y=0} = \left.\dfrac{\partial u}{\partial y}\right|_{y=2} = 0.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 五（8 分，超纲）

<div class="exam-body" v-pre>
<p>写出泛函 <span class="tex-math tex-display">J[y(x)] = \int_1^2 (y'^2 - 2xy)\,\mathrm{d}x</span> 的 Euler 方程并求出满足边界条件 <span class="tex-math">y(1) = 0,\ y(2) = -1</span> 的极值元。</p>
</div>

## 六（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial r^2} + \dfrac{1}{r}\dfrac{\partial u}{\partial r} + \dfrac{\partial^2 u}{\partial z^2} = 0, &amp; (0 &lt; r &lt; 1,\ 0 &lt; z &lt; 1), \\[8pt]
|u(0, z)| &lt; +\infty,\ u(1, z) = 0, \\
u(r, 0) = 0,\ u(r, 1) = 1 - r.
\end{cases}</span></p>
</div>

## 七（14 分）

<div class="exam-body" v-pre>
<p>求初值问题 <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 2 u_y + u + f(t, x, y), &amp; (t &gt; 0,\ -\infty &lt; x, y &lt; +\infty), \\
u|_{t=0} = \phi(x, y)
\end{cases}</span> 的解的积分表达式。</p>
</div>

## 八（8 分）

<div class="exam-body" v-pre>
<p>设空间区域 <span class="tex-math">V = \{(x, y, z) \mid x &gt; 0,\ y &gt; 0\}</span>，试求定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 G = -\delta(x - \xi, y - \eta, z - \zeta), &amp; ((x, y, z) \in V,\ (\xi, \eta, \zeta) \in V), \\
G|_S = 0, &amp; (\text{其中 } S \text{ 是 } V \text{ 的边界})
\end{cases}</span> 的解 <span class="tex-math">G(x, y, z; \xi, \eta, \zeta)</span>。</p>
</div>

## 九（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + \sin \dfrac{3}{2}x, &amp; (t &gt; 0,\ 0 &lt; x &lt; \pi), \\[6pt]
u(t, 0) = 0,\ u_x(t, \pi) = 1, \\[4pt]
u(0, x) = x + \sin \dfrac{x}{2} + 5\sin \dfrac{5x}{2},\ u_t(0, x) = \sin \dfrac{3x}{2}.
\end{cases}</span></p>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">(x^\gamma J_\gamma)' = x^\gamma J_{\gamma-1},\quad N_{\gamma 1n}^2 = \dfrac{a^2}{2} J_{\gamma+1}^2(\omega_{1n} a).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\dfrac{1}{\pi}\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t} \cos\lambda x \,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}} \exp\!\left(-\dfrac{x^2}{4a^2 t}\right).</span></p>
</dd>
</dl>
</div>
