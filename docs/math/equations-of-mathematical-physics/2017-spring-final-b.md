---
title: "2017 年春季学期数学物理方程（B）期末试卷"
---

# 2017 年春季学期数学物理方程（B）期末试卷

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2017-spring-final-b-answers) / [试题+答案](/math/equations-of-mathematical-physics/2017-spring-final-b-with-answers) · [下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2017-spring-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2017-spring-final-b/2017-spring-final-b.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求方程 <span class="tex-math">u_x + y u_{xy} = 0</span> 的一般解。</p>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>求解一维半无界弦的自由振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 9u_{xx},\ (t &gt; 0,\ 0 &lt; x &lt; +\infty),\\[4pt]
u|_{x=0} = 0,\\[4pt]
u|_{t=0} = x,\ u_t|_{t=0} = 2\sin x.
\end{cases}</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>考察一维有界限振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + f(t,x),\ (t &gt; 0,\ 0 &lt; x &lt; \pi),\\[4pt]
u|_{x=0} = 0,\ u_x|_{x=\pi} = 0,\\[4pt]
u|_{t=0} = \sin\frac{3}{2}x,\ u_t|_{t=0} = \sin\frac{x}{2}.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x) = 0</span> 时，求出上述定解问题的解 <span class="tex-math">u_1(x)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x) = \sin\frac{x}{2}\sin\omega t</span>，<span class="tex-math">(\omega \neq k + \frac{1}{2},\ k \in \mathbb{N})</span> 时，求出上述定解问题的解 <span class="tex-math">u_2(t,x)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>指出定解问题中方程非齐次项 <span class="tex-math">f(t,x)</span>，边界条件和初始条件的物理意义。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = \dfrac{1}{x}\dfrac{\partial}{\partial x}\Big(x\dfrac{\partial u}{\partial x}\Big) + u,\ (t &gt; 0,\ 0 &lt; x &lt; 1),\\[8pt]
u|_{x=0}\ \text{有界},\ u_x|_{x=1} = 0,\\[4pt]
u|_{t=0} = \varphi(x).
\end{cases}</span></p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>求解如下泊松方程的边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + u_{yy} + u_{zz} = z,\ (x^2 + y^2 + z^2 &lt; 1),\\[4pt]
u|_{x^2 + y^2 + z^2 = 1} = 0.
\end{cases}</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>设区域 <span class="tex-math">\Omega = \{(x,y)\,|\,y \geq x\}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求区域 <span class="tex-math">\Omega</span> 上的 Poisson 方程 Dirichlet 边值问题的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解如下 Poisson 方程的 Dirichlet 边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0,\ \big((x,y) \in \Omega\big),\\[4pt]
u(x,x) = \phi(x).
\end{cases}</span></p>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>考察定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx} + 3u,\ (-\infty &lt; x &lt; +\infty,\ t &gt; 0),\\[4pt]
u(0,x) = \varphi(x).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出上述定解问题相应的基本解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi(x) = x</span> 时，求解上述定解问题。</p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>拉普拉斯算子 <span class="tex-math">\Delta_3</span> 在各个坐标系下的表达形式 <span class="tex-math tex-display">\begin{aligned}
\Delta_3 &amp;= \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}
= \frac{1}{r}\frac{\partial}{\partial r}\Big(r\frac{\partial}{\partial r}\Big) + \frac{1}{r^2}\frac{\partial^2}{\partial\theta^2} + \frac{\partial^2}{\partial z^2}\\
&amp;= \frac{1}{r^2}\frac{\partial}{\partial r}\Big(r^2\frac{\partial}{\partial r}\Big) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\Big(\sin\theta\frac{\partial}{\partial\theta}\Big) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>二阶欧拉方程：<span class="tex-math">x^2y'' + pxy' + qy = f(x)</span>，在作变量代换 <span class="tex-math">x = \mathrm{e}^t</span> 下，可以约化为常系数线性微分方程： <span class="tex-math">\dfrac{d^2y}{dt^2} + (p - 1)\dfrac{dy}{dt} + qy = f\left(\mathrm{e}^t\right)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Legendre 方程：<span class="tex-math">\big[(1 - x^2)y'\big]' + \lambda y = 0</span>；<span class="tex-math">n</span> 阶 Legendre 多项式： <span class="tex-math tex-display">P_n(x) = \sum_{k=0}^{[\frac{n}{2}]} \frac{(-1)^k(2n - 2k)!}{2^nk!(n-k)!(n-2k)!}x^{n-2k} = \frac{1}{2^nn!}\frac{d^n}{dx^n}(x^2 - 1)^n;</span> Legendre 多项式的母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \sum\limits_{n=0}^{+\infty} P_n(x)t^n</span>，<span class="tex-math">(|t| &lt; 1)</span>； Legendre 多项式的模平方：<span class="tex-math">\|P_n(x)\|^2 = \dfrac{2}{2n+1}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 阶 Bessel 方程：<span class="tex-math">x^2y'' + xy' + (x^2 - \nu^2)y = 0</span>；<span class="tex-math">\nu</span> 阶 Bessel 函数： <span class="tex-math tex-display">J_\nu(x) = \sum_{l=0}^{+\infty}(-1)^k\frac{1}{k!\,\Gamma(k + \nu + 1)}\Big(\frac{x}{2}\Big)^{2k+\nu};</span> <span class="exam-errata">（勘误：求和下标原文作 <span class="tex-math">l=0</span>，应为 <span class="tex-math">k=0</span>）</span> Bessel 函数的母函数：<span class="tex-math">\mathrm{e}^{\frac{x}{2}}(\zeta - \zeta^{-1}) = \sum\limits_{n=-\infty}^{+\infty} J_n(x)\zeta^n</span><span class="exam-errata">（勘误：指数应为 <span class="tex-math">\frac{x}{2}(\zeta - \zeta^{-1})</span>）</span>；Bessel 函数在三类边界条件下的模平方： <span class="tex-math tex-display">N_{\nu1n}^2 = \frac{a^2}{2}J_{\nu+1}^2(\omega_{1n}a),\quad
N_{\nu2n}^2 = \frac{1}{2}\Big[a^2 - \frac{\nu^2}{\omega_{2n}^2}\Big]J_\nu^2(\omega_{2n}a),</span> <span class="tex-math tex-display">N_{\nu3n}^2 = \frac{1}{2}\Big[a^2 - \frac{\nu^2}{\omega_{2n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\Big]J_\nu^2(\omega_{3n}a).</span> <span class="exam-errata">（勘误：分母原文作 <span class="tex-math">\omega_{2n}^2</span>，应为 <span class="tex-math">\omega_{3n}^2</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>傅里叶变换和逆变换： <span class="tex-math tex-display">\mathcal{F}[f](\lambda) = \int_{-\infty}^{+\infty} f(x)\mathrm{e}^{i\lambda x}\,dx;\quad \mathcal{F}^{-1}[F](x) = \frac{1}{2\pi}\int_{-\infty}^{+\infty} F(\lambda)\mathrm{e}^{-i\lambda x}\,d\lambda;\quad \mathcal{F}^{-1}[\mathrm{e}^{-\lambda^2}] = \frac{1}{2\sqrt{\pi}}\mathrm{e}^{-\frac{x^2}{4}}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>拉普拉斯变换：<span class="tex-math">L[f(t)] = \displaystyle\int_0^{+\infty} f(t)\mathrm{e}^{-pt}</span>，<span class="tex-math">p = \sigma + is</span>；<span class="tex-math">L[\mathrm{e}^{\alpha t}] = \dfrac{1}{p - \alpha}</span>，<span class="tex-math">L[t^\alpha] = \dfrac{\Gamma(\alpha + 1)}{p^{\alpha+1}}</span>，<span class="tex-math">L[\sin t] = \dfrac{1}{p^2 + 1}</span>，<span class="tex-math">L[\cos t] = \dfrac{p}{p^2 + 1}</span>，<span class="tex-math">L\Big[\dfrac{1}{\sqrt{\pi t}}\mathrm{e}^{\frac{a^2}{4t}}\Big] = \dfrac{\mathrm{e}^{-a\sqrt{p}}}{\sqrt{p}}</span><span class="exam-errata">（勘误：指数原文作 <span class="tex-math">\frac{a^2}{4t}</span>，应为 <span class="tex-math">-\frac{a^2}{4t}</span>；前文拉普拉斯变换定义亦漏写 <span class="tex-math">\mathrm{d}t</span>）</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>拉普拉斯方程 <span class="tex-math">\Delta_3 u = \delta(M)</span> 的基本解：<br />
二维，<span class="tex-math">U(x,y) = -\dfrac{1}{2\pi}\ln\dfrac{1}{r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2}</span>；<br />
三维，<span class="tex-math">U(x,y,z) = -\dfrac{1}{4\pi r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2 + z^2}</span>。</p>
</dd>
</dl>
</div>
