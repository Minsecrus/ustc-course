---
title: "2006 年春季学期数学物理方程（A）期末试卷"
---

# 2006 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2006-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2006-spring-final-a/2006-spring-final-a.tex)

</div>

## 一、（10 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
x \dfrac{\partial u}{\partial x} + \dfrac{\partial u}{\partial y} = 0, \\[8pt]
u\big|_{y=0} = x^2.
\end{cases}</span></p>
</div>

## 二、（12 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_{xx} + 2u_{xy} - 3u_{yy} = 1, \\[6pt]
u(x, 0) = 3x^2, &amp; u_y(x, 0) = \dfrac{x}{2}.
\end{cases}</span></p>
</div>

## 三、（12 分）求解以下固有值问题（计算结果中要明确指出固有值和固有函数）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{1}{x}(XY')' + \lambda Y = 0, &amp; (0 &lt; x &lt; 1), \\[8pt]
|Y(0)| &lt; +\infty, &amp; Y(1) = 0.
\end{cases}</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">\dfrac{1}{x}(XY')'</span>，疑为 <span class="tex-math">\dfrac{1}{x}(xY')'</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Y'' + \lambda Y = 0, &amp; (0 &lt; x &lt; 2), \\[6pt]
Y(0) = 0, &amp; Y'(2) = 0.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 四、（14 分，超纲）

<div class="exam-body" v-pre>
<p>写出泛函 <span class="tex-math tex-display">J[u(x, y)] = \iint_{x^2 + y^2 \le 1} \left[\left(\frac{\partial u}{\partial x}\right)^2 + \left(\frac{\partial u}{\partial y}\right)^2 - 2xyu\right] \,\mathrm{d}x \,\mathrm{d}y</span> 的 Euler 方程并求出满足边界条件 <span class="tex-math">u\big|_{x^2 + y^2 = 1} = 1</span> 的极小元。</p>
</div>

## 五、（8 分）

<div class="exam-body" v-pre>
<p>将函数 <span class="tex-math">f(x) = \delta(x)</span> 在 <span class="tex-math">[-1, 1]</span> 上按 Legendre 多项式 <span class="tex-math">P_n(x)</span> 展开。</p>
</div>

## 六、（14 分）求定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + \cos 3\pi x, &amp; (x \in [0, 1],\; t &gt; 0), \\[6pt]
u_x(t, 0) = u_x(t, 1) = 0, \\[6pt]
u_t(0, x) = 0, &amp; u(0, x) = 2\cos \pi x + 4\cos 2\pi x.
\end{cases}</span></p>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>求函数 <span class="tex-math">f_1(x) = \delta(x - 1)</span>，<span class="tex-math">f_2(x) = \mathrm{e}^{\mathrm{i}x}</span>，<span class="tex-math">f_3(x) = \cos x</span> 的 Fourier 变换 <span class="tex-math">\mathcal{F}[f_1(x)], \mathcal{F}[f_2(x)], \mathcal{F}[f_3(x)]</span> 并利用 Fourier 变换求初值问题 <span class="tex-math tex-display">\begin{cases}
u_t = 2u_{xx} + u + f(t, x), &amp; (t &gt; 0,\; -\infty &lt; x &lt; +\infty), \\[6pt]
u\big|_{t=0} = \phi(x).
\end{cases}</span> 的基本解，再利用相应公式解出此初值问题。</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>已知半空间的场位方程的第一边值问题为： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = -f(x, y, z), &amp; (x &gt; 0), \\[6pt]
u\big|_{x=0} = \phi(y, z).
\end{cases}
\tag{1}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出此边值问题的 Green 函数 <span class="tex-math">G</span> 满足的定解问题，并求出 Green 函数 <span class="tex-math">G</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当在半空间的场位方程的第一边值问题 (1) 中取 <span class="tex-math">f(x, y, z) = 0</span> 时，导出解 <span class="tex-math">u(x, y, z)</span> 的积分公式。</p>
</dd>
</dl>
</div>

## 九、（6 分）

<div class="exam-body" v-pre>
<p>用球函数将以下函数展开： <span class="tex-math tex-display">f(\theta, \varphi) = \sin^2 \theta \left(\cos^2 \varphi + 15\cos \theta \cos 2\varphi\right).</span></p>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">(1 - 2xt + t^2)^{-\frac{1}{2}} = \sum_{n=0}^{+\infty} P_n(x) t^n, \quad (|t| &lt; 1,\; |x| \le 1)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">P_n^m(x) = (1 - x^2)^{\frac{m}{2}} \frac{\,\mathrm{d}^m}{\,\mathrm{d}x^m} P_n(x), \; (m \le n); \quad P_n(x) = \frac{1}{2^n n!} \frac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n, \; (n = 0, 1, 2, \cdots)</span></p>
</dd>
</dl>
</div>
