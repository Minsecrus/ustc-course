---
title: "2020 年春季学期数理方程（B）期末试卷（毕业年级重修）"
---

# 2020 年春季学期数理方程（B）期末试卷（毕业年级重修）

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2020-spring-final-b-grad-answers) / [试题+答案](/math/equations-of-mathematical-physics/2020-spring-final-b-grad-with-answers) · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-b-grad.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final-b-grad/2020-spring-final-b-grad.tex)

</div>

## 一、（共 18 分）

<div class="exam-body" v-pre>
<p>求解下列 Cauchy 问题.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx}, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u\big|_{t=0} = x^2,\quad u_t\big|_{t=0} = \cos 2x.
\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x\partial y} = 20,\\[3mm]
u(0,y) = y^2,\quad u(x,0) = \sin x.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 二、（共 18 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Y''(x) + \lambda Y(x) = 0, &amp; (0&lt;x&lt;\pi)\\
Y'(0) = 0,\quad Y'(\pi) = 0.
\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
x^2Y''(x) + xY'(x) + \lambda Y(x) = 0, &amp; (1&lt;x&lt;b)\\
Y(1) = 0,\quad Y'(b) = 0.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 三、（共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求周期边界条件下 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (t&gt;0,\ 0&lt;x&lt;1)\\
u(t,0) = u(t,1),\quad u_x(t,0) = u_x(t,1)
\end{cases}</span> 的分离变量解 <span class="tex-math">u = T(t)X(x)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (t&gt;0,\ 0&lt;x&lt;1)\\
u(t,0) = u(t,1),\quad u_x(t,0) = u_x(t,1),\\
u(0,x) = \sin 2\pi x,\quad u_t(0,x) = 2\pi\cos 2\pi x.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 四、（共 14 分）

<div class="exam-body" v-pre>
<p>求解 <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + u &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u\big|_{t=0} = \delta(x+1)
\end{cases}</span></p>
</div>

## 五、（共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P_n</span> 为 <span class="tex-math">n</span>-阶勒让德函数，写出 <span class="tex-math">P_0(x), P_1(x), P_2(x)</span>，并计算积分 <span class="tex-math">\displaystyle\int_{-1}^{1}(20+x)\,P_2(x)\,\mathrm{d}x</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r&lt;2)\\
u\big|_{r=2} = 3\cos 2\theta.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 六、（共 14 分）

<div class="exam-body" v-pre>
<p>已知平面区域 <span class="tex-math">D = \{(x,y)\mid -\infty&lt;x&lt;+\infty,\ y&lt;1\}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">D</span> 内泊松方程第一边值问题的格林函数所满足的定解问题，并求出 Green 函数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解定解问题：其中常数 <span class="tex-math">a&gt;0</span> <span class="tex-math tex-display">\begin{cases}
u_{xx} + a^2u_{yy} = 0, &amp; (-\infty&lt;x&lt;+\infty,\ y&lt;1)\\
u\big|_{y=1} = \varphi(x).
\end{cases}</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 1}^2 = \|J_\nu(\omega x)\|_1^2 = \dfrac{a^2}{2}J_{\nu+1}^2(\omega a)</span>.</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu'(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 2}^2 = \|J_\nu(\omega x)\|_2^2 = \dfrac{1}{2}\left[a^2 - \dfrac{\nu^2}{\omega^2}\right]J_\nu^2(\omega a)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{d^n}{dx^n}(x^2-1)^n,\ n = 0,1,2,3,\dots</span>，</p>
<p>母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x)t^n</span>，递推公式：<span class="tex-math">P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x)</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{\pi}\int_0^{+\infty} e^{-a^2\lambda^2 t}e^{i\lambda x}d\lambda = \frac{1}{\pi}\int_0^{+\infty} e^{-a^2\lambda^2 t}\cos\lambda x\,d\lambda = \frac{1}{2a\sqrt{\pi t}}\exp\left(-\frac{x^2}{4a^2t}\right)</span><span class="exam-errata">（勘误：第一个等号不成立，左端应为 <span class="tex-math">\frac{1}{2\pi}\int_{-\infty}^{+\infty}</span> 或取实部（因虚部 <span class="tex-math">\sin\lambda x</span> 在 <span class="tex-math">(0,+\infty)</span> 上积分不为零））</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>2 维泊松方程基本解为 <span class="tex-math">u = \frac{1}{2\pi}\ln r</span>，这里 <span class="tex-math">(r,\theta)</span> 为极坐标。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>由平面区域 D 内 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M;M_0)</span>，求得 Poisson 方程第一边值问题解 <span class="tex-math">u(M)</span> 的公式是： <span class="tex-math tex-display">u(M) = -\int\limits_S \varphi(M_0)\frac{\partial G}{\partial n}(M;M_0)\,dS + \iint\limits_D f(M_0)G(M;M_0)\,dM_0.</span> 其中 <span class="tex-math">S</span> 为 D 的边界。</p>
</dd>
</dl>
</div>
