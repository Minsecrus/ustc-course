---
title: "2007 年春季学期数学物理方程（A）期末试卷"
---

# 2007 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2007-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2007-spring-final-a/2007-spring-final-a.tex)

</div>

## 一、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u = u(x, y)</span>，求偏微分方程 <span class="tex-math tex-display">\frac{\partial^2 u}{\partial x \partial y} = x</span> 的通解。</p>
</div>

## 二、（15 分）求解以下固有值问题（计算结果中要明确指出固有值和固有函数）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Y'' + \lambda Y = 0, &amp; (0 &lt; x &lt; 2), \\[6pt]
Y(0) = Y(2) = 0.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Y'' + \lambda Y = 0, &amp; (-\infty &lt; x &lt; +\infty), \\[6pt]
Y(x) = Y(x + 2).
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
x^2 Y'' + xY' + (\lambda x^2 - 1)Y = 0, &amp; (0 &lt; x &lt; 1), \\[6pt]
|Y(0)| &lt; +\infty, &amp; Y(1) = 0.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 三、（12 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx}, &amp; (t &gt; 0,\; -\infty &lt; x &lt; +\infty), \\[6pt]
u(0, x) = x^2, &amp; u_t(0, x) = x + 1.
\end{cases}</span></p>
</div>

## 四、（10 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
(x^2 + 1)\dfrac{\partial u}{\partial x} + \dfrac{\partial u}{\partial y} = 0, \\[8pt]
u\big|_{x=0} = y^2.
\end{cases}</span></p>
</div>

## 五、（15 分）求解定解问题

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + \mathrm{e}^t \sin 2x, &amp; (t &gt; 0,\; 0 &lt; x &lt; \pi), \\[6pt]
u(t, 0) = u(t, \pi) = 0, \\[6pt]
u(0, x) = \sin x + 4\sin 5x, &amp; u_t(0, x) = 0.
\end{cases}</span></p>
</div>

## 六、（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（9 分）求解初值问题： <span class="tex-math tex-display">\begin{cases}
U_t = U_{xx} + 2U_x, &amp; (t &gt; 0,\; -\infty &lt; x &lt; +\infty), \\[6pt]
U\big|_{t=0} = \delta(x).
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（5 分）求初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + 2u_x + f(t, x), &amp; (t &gt; 0,\; -\infty &lt; x &lt; +\infty), \\[6pt]
u\big|_{t=0} = \varphi(x)
\end{cases}</span> 的解的积分表达式。</p>
</dd>
</dl>
</div>

## 七、（10 分，超纲）

<div class="exam-body" v-pre>
<p>写出泛函 <span class="tex-math tex-display">J[u(x, y, z)] = \iiint_{x^2 + y^2 + z^2 \le 1} \left[\left(\frac{\partial u}{\partial x}\right)^2 + \left(\frac{\partial u}{\partial y}\right)^2 + \left(\frac{\partial u}{\partial z}\right)^2 - 2u\right] \,\mathrm{d}x \,\mathrm{d}y \,\mathrm{d}z</span> 的 Euler 方程并求出满足边界条件 <span class="tex-math">u\big|_{x^2 + y^2 + z^2 = 1} = x^2 + y^2</span> 的极值元。</p>
</div>

## 八、（8 分）

<div class="exam-body" v-pre>
<p>设平面区域 <span class="tex-math">D = \{(x, y) \mid y &gt; 0,\; x^2 + y^2 &lt; 1\}</span>，试求定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_2 G = -\delta(x - \xi, y - \eta), &amp; ((x, y) \in D,\; (\xi, \eta) \in D), \\[6pt]
G\big|_L = 0, &amp; (L \text{ 为 } D \text{ 的边界})
\end{cases}</span> 的解 <span class="tex-math">G(x, y; \xi, \eta)</span>。</p>
</div>

## 九、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V = \{(x, y, z) \mid x^2 + y^2 + z^2 &gt; 1\}</span> 的方程： <span class="tex-math tex-display">U_{xx} + 4U_{yy} + 9U_{zz} = \delta(x - 1, y - 2, z - 3), \quad (\text{其中 } (x, y, z) \in V)</span> 的满足 <span class="tex-math">\lim\limits_{x^2 + y^2 + z^2 \to +\infty} U = 0</span> 的所有解。</p>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">P_n(x) = \frac{1}{2^n n!} \frac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n, \quad n = 0, 1, 2, \cdots</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{1}{\pi} \int_0^{+\infty} \mathrm{e}^{-a^2 \lambda^2 t} \cos \lambda x \,\mathrm{d}\lambda = \frac{1}{2a\sqrt{\pi t}} \exp\left(-\frac{x^2}{4a^2 t}\right)</span></p>
</dd>
</dl>
</div>
