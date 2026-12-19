---
title: "2009 年春季学期数学物理方程（A）期末试卷"
---

# 2009 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2009-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2009-spring-final-a/2009-spring-final-a.tex)

</div>

## 一（12 分）

<div class="exam-body" v-pre>
<p>求下面方程的通解： <span class="tex-math tex-display">u_{xx} - u_{yy} = x^2 - y^2.</span></p>
</div>

## 二（13 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
(x^2 + 1)\dfrac{\partial u}{\partial x} + y\dfrac{\partial u}{\partial y} = 0, \\[8pt]
u|_{x=0} = y^2.
\end{cases}</span></p>
</div>

## 三（15 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (0 &lt; x, \xi &lt; 1), \\
u_x|_{x=0} = u_x|_{x=1} = 0, \\
u|_{t=0} = 0,\ u_t|_{t=0} = \delta(x - \xi).
\end{cases}</span></p>
</div>

## 四（10 分）

<div class="exam-body" v-pre>
<p>求矩形域 <span class="tex-math">[0, a] \times [0, b]</span> 上问题 <span class="tex-math tex-display">\begin{cases}
u_{xx} + u_{yy} + u_x + \lambda u = 0, \\
u|_{x=0} = u|_{x=a} = u|_{y=0} = u|_{y=b} = 0
\end{cases}</span> 的固有值和固有函数。</p>
</div>

## 五（15 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r, \theta, \varphi)</span> 为球坐标： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 1, &amp; (r &lt; 1), \\
u|_{r=1} = \cos 2\theta.
\end{cases}</span></p>
</div>

## 六（15 分）

<div class="exam-body" v-pre>
<p>先求下面 Cauchy 问题的基本解，再求该定解问题解的积分公式： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 2 u_x + f(t, x), &amp; (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0, x) = \phi(x).
\end{cases}</span></p>
</div>

## 七（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">D</span> 为圆心在原点，半径 <span class="tex-math">r_0</span> 的圆盘，考虑定解问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = a^2 \Delta_2 u, &amp; (t &gt; 0,\ M(x, y) \in D), \\[8pt]
\left.\dfrac{\partial u}{\partial n}\right|_{M(x, y) \in \partial D} = 0, \\[8pt]
u(0, M) = \phi(x, y).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">u(t, M)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明 <span class="tex-math">\displaystyle\int_D u(t, M)\,\mathrm{d}M = \int_D \phi(M)\,\mathrm{d}M</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任意 <span class="tex-math">M \in D</span>，求极限 <span class="tex-math">\displaystyle\lim_{t \to \infty} u(t, M)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试从物理上说明 2、3 小题的意义。</p>
</dd>
</dl>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n,\ n = 0, 1, 2, \cdots</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t} \cos\lambda x \,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}} \exp\!\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>柱坐标下： <span class="tex-math tex-display">\Delta_3 = \dfrac{1}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2}{\partial\theta^2} + \dfrac{\partial^2}{\partial z^2}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>球坐标下： <span class="tex-math tex-display">\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\!\left(\sin\theta\dfrac{\partial}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2}{\partial\varphi^2}.</span></p>
</dd>
</dl>
</div>
