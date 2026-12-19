---
title: "2016 年春季学期数学物理方程（B）期末试卷"
---

# 2016 年春季学期数学物理方程（B）期末试卷

<div class="exam-links">

[下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2016-spring-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2016-spring-final-b/2016-spring-final-b.tex)

</div>

## 一（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数： <span class="tex-math tex-display">\begin{cases}
Y''(x) + \lambda Y(x) = 0, &amp; (0 &lt; x &lt; 16), \\
Y'(0) = 0,\ Y'(16) = 0.
\end{cases}</span></p>
</div>

## 二（16 分）

<div class="exam-body" v-pre>
<p>利用分离变量法求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4 u_x x, &amp; (t &gt; 0,\ 0 &lt; x &lt; 5), \\
u(t, 0) = u(t, 5) = 0, \\
u(0, x) = \phi(x).
\end{cases}</span> <span class="exam-errata">（勘误：原文方程排版为 <span class="tex-math">u_t = 4u_x x</span>，疑为 <span class="tex-math">u_t = 4u_{xx}</span>。）</span></p>
<p>并求 <span class="tex-math">\phi(x) = \delta(x - 2)</span> 时此定解问题的解。</p>
</div>

## 三（14 分）

<div class="exam-body" v-pre>
<p>考虑初值问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4 u_{xx} + f(t, x), &amp; (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u|_{t=0} = x^2,\ u_t|_{t=0} = \sin 2x.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如取 <span class="tex-math">f(t, x) = 0</span>，求此初值问题的解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如取 <span class="tex-math">f(t, x) = t^2 x^2</span>，求此初值问题相应的解。</p>
</dd>
</dl>
</div>

## 四（14 分）

<div class="exam-body" v-pre>
<p>求解以下初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4 u_{xx} + 5u, &amp; (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u|_{t=0} = \phi(x).
\end{cases}</span> 并指出当 <span class="tex-math">\phi(x) = \mathrm{e}^{-x^2}</span> 时此定解问题的解。</p>
</div>

## 五（16 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{rr} + \dfrac{1}{r} u_r, &amp; (0 &lt; r &lt; 1), \\[6pt]
|u(t, 0)| &lt; +\infty,\ u(t, 1) = 0, \\
u|_{t=0} = \phi(r).
\end{cases}</span> 并算出 <span class="tex-math">\phi(r) = J_0(ar) + 3J_0(br)</span> 时的解，其中 <span class="tex-math">0 &lt; a &lt; b</span>，且 <span class="tex-math">J_0(a) = J_0(b) = 0</span>。</p>
</div>

## 六（14 分）

<div class="exam-body" v-pre>
<p>已知下半空间 <span class="tex-math">V = \{(x, y, z) \mid x &lt; 0,\ -\infty &lt; x, y &lt; +\infty\}</span>。<span class="exam-errata">（勘误：原文条件为 <span class="tex-math">x &lt; 0</span>，疑为 <span class="tex-math">z &lt; 0</span>。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出 <span class="tex-math">V</span> 内泊松方程第一边值问题的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
4 u_{xx} + u_{yy} + u_{zz} = 0, &amp; (z &lt; 0,\ -\infty &lt; x, y &lt; +\infty), \\
u|_{z=0} = \varphi(x, y).
\end{cases}</span></p>
</dd>
</dl>
</div>

## 七（6 分）

<div class="exam-body" v-pre>
<p>对于三维波动方程 <span class="tex-math tex-display">u_{tt} = a^2 \Delta_3 u, \quad (a &gt; 0,\ t &gt; 0,\ -\infty &lt; x, y, z &lt; +\infty)</span> 它的形如 <span class="tex-math">u = u(t, r) = T(t) R(r)</span> 的解称为方程的可分离变量的径向对称解，求方程满足 <span class="tex-math">\displaystyle\lim_{t \to +\infty} u = 0</span> 的可分离变量的径向对称解，这里 <span class="tex-math">r = \sqrt{x^2 + y^2 + z^2}</span>。</p>
</div>

## 八（8 分）

<div class="exam-body" v-pre>
<p>考虑固有值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\mathrm{d}}{\mathrm{d}x}[(1 - x^2) y'] + \lambda y = 0, &amp; (0 &lt; x &lt; 1), \\[6pt]
y'(0) = 0,\ |y(1)| &lt; +\infty.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求此固有值问题的固有值和固有函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>把 <span class="tex-math">f(x) = 2x + 1</span> 按此固有值问题所得到的固有函数系展开。</p>
</dd>
</dl>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r} r \dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial\theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span> <span class="exam-errata">（勘误：原文多写一个因子 <span class="tex-math">r</span>，应为 <span class="tex-math">\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\frac{\partial u}{\partial r}\right)</span>。）</span>，</p>
<p>球坐标系：<span class="tex-math">r^2 \dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\!\left(\sin\theta\dfrac{\partial u}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial\varphi^2}</span>。<span class="exam-errata">（勘误：原文首项误写为 <span class="tex-math">r^2\frac{\partial}{\partial r}</span>，应为 <span class="tex-math">\frac{1}{r^2}\frac{\partial}{\partial r}</span>，且漏写左端 <span class="tex-math">\Delta_3 u =</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 1}^2 = \|J_\nu(\omega x)\|_1^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega a)</span>。</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu'(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 2}^2 = \|J_\nu(\omega x)\|_2^2 = \dfrac{1}{2}\!\left[a^2 - \dfrac{\nu^2}{\omega^2}\right] J_\nu^2(\omega a)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">\displaystyle\int_{-1}^1 P_n^2(x)\,\mathrm{d}x = \dfrac{2}{2n+1}</span>，<span class="tex-math">n = 0, 1, 2, \cdots</span>，</p>
<p>母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x) t^n</span>，递推公式：<span class="tex-math">P_{n+1}'(x) - P_{n-1}'(x) = (2n + 1) P_n(x)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t} \cos\lambda x \,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}} \exp\!\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">G(M; M_0)</span> 是三维 Poisson 方程第一边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = -f(M), &amp; (M = (x, y, z) \in V), \\
u|_S = \phi(M)
\end{cases}</span> 对应的 Green 函数，则 <span class="tex-math tex-display">u(M_0) = -\iint_S \phi(M)\dfrac{\partial G}{\partial n}(M; M_0)\,\mathrm{d}S + \iiint_V f(M) G(M; M_0)\,\mathrm{d}M,</span> 其中 <span class="tex-math">M_0 = (\xi, \eta, 0)</span>。<span class="exam-errata">（勘误：原文为 <span class="tex-math">M_0 = (\xi, \eta, 0)</span>，对一般内点应为 <span class="tex-math">M_0 = (\xi, \eta, \zeta)</span>。）</span></p>
</dd>
</dl>
</div>
