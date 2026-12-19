---
title: "2019 年春季学期数学物理方程（B）期末试卷"
---

# 2019 年春季学期数学物理方程（B）期末试卷

<div class="exam-links">

[下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2019-spring-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2019-spring-final-b/2019-spring-final-b.tex)

</div>

## 一

<div class="exam-body" v-pre>
<p>设有一个均匀圆柱物体，半径为 <span class="tex-math">a</span>，高为 <span class="tex-math">h</span>，侧面在温度为零的空气中自由冷却。上底绝热，下底温度为 <span class="tex-math">g(t, x, y)</span>，初始温度为 <span class="tex-math">\varphi(x, y, z)</span>，试写出圆柱体内温度所满足的定解问题。（不用求解，仅列方程）</p>
</div>

## 二

<div class="exam-body" v-pre>
<p>求解一维无界弦的振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} - 4t + 2x, &amp; (-\infty &lt; x &lt; +\infty,\ t &gt; 0), \\
u|_{t=0} = x^2,\ u_t|_{t=0} = \sin 3x.
\end{cases}</span></p>
</div>

## 三

<div class="exam-body" v-pre>
<p>求解固有值问题： <span class="tex-math tex-display">\begin{cases}
y'' + 2y' + \lambda y = 0, &amp; (0 &lt; x &lt; 9), \\
y(0) = y(9) = 0.
\end{cases}</span></p>
</div>

## 四

<div class="exam-body" v-pre>
<p>求解一维有界弦的振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (0 &lt; x &lt; 1,\ t &gt; 0), \\
u|_{x=0} = u|_{x=1} = 1, \\
u|_{t=0} = 0,\ u_t|_{t=0} = 0.
\end{cases}</span></p>
</div>

## 五

<div class="exam-body" v-pre>
<p>求解如下泊松方程的边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (x^2 + y^2 &lt; 1,\ 0 &lt; z &lt; 1), \\
u|_{x^2+y^2=1} = 0, \\
u|_{z=0} = 0,\ u|_{z=1} = 1 - (x^2 + y^2).
\end{cases}</span></p>
</div>

## 六

<div class="exam-body" v-pre>
<p>求解热传导问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + u, &amp; (-\infty &lt; x &lt; +\infty,\ t &gt; 0), \\
u(0, x) = \mathrm{e}^{-x^2}.
\end{cases}</span></p>
</div>

## 七

<div class="exam-body" v-pre>
<p>设平面区域 <span class="tex-math">\Omega = \{(x, y) \mid x + y &gt; 0\}</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出区域 <span class="tex-math">\Omega</span> 的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求出区域 <span class="tex-math">\Omega</span> 的定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, &amp; (x, y) \in \Omega, \\
u(x, -x) = \varphi(x).
\end{cases}</span></p>
</dd>
</dl>
</div>

## 八

<div class="exam-body" v-pre>
<p>计算积分 <span class="tex-math tex-display">\int_{-1}^1 P_4(x)(1 + x + 2x^2 + 3x^3 + 4x^4)\,\mathrm{d}x.</span></p>
<hr />
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>拉普拉斯算子 <span class="tex-math">\Delta_3</span> 在各个坐标系下的表达形式： <span class="tex-math tex-display">\begin{aligned}
\Delta_3 &amp;= \dfrac{\partial^2}{\partial x^2} + \dfrac{\partial^2}{\partial y^2} + \dfrac{\partial^2}{\partial z^2}
= \dfrac{1}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2}{\partial\theta^2} + \dfrac{\partial^2}{\partial z^2} \\
&amp;= \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\!\left(\sin\theta\dfrac{\partial}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2}{\partial\varphi^2}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Legendre 方程：<span class="tex-math">[(1 - x^2) y']' + \lambda y = 0</span>；<span class="tex-math">n</span> 阶 Legendre 多项式： <span class="tex-math tex-display">P_n(x) = \sum_{k=0}^{\left[\frac{n}{2}\right]} \dfrac{(-1)^k (2n - 2k)!}{2^n k! (n - k)! (n - 2k)!} x^{n-2k} = \dfrac{1}{2^n n!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n;</span> Legendre 多项式的母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x) t^n</span>，<span class="tex-math">(|t| &lt; 1)</span>；</p>
<p>Legendre 多项式的模平方：<span class="tex-math">\|P_n(x)\|^2 = \dfrac{2}{2n + 1}</span>。</p>
<p>Legendre 多项式满足的递推公式（<span class="tex-math">n \ge 1</span>）：<span class="tex-math">(n + 1) P_{n+1}(x) - x(2n + 1) P_n(x) + n P_{n-1}(x) = 0</span>，<span class="tex-math">n P_n(x) - x P_n'(x) + P_{n-1}'(x) = 0</span>，<span class="tex-math">n P_{n-1}(x) - P_n'(x) + x P_{n-1}'(x) = 0</span>，<span class="tex-math">P_{n+1}'(x) - P_{n-1}'(x) = (2n + 1) P_n(x)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 阶 Bessel 方程：<span class="tex-math">x^2 y'' + x y' + (x^2 - \nu^2) y = 0</span>；<span class="tex-math">\nu</span> 阶 Bessel 函数： <span class="tex-math tex-display">J_\nu(x) = \sum_{l=0}^{+\infty} (-1)^k \dfrac{1}{k!\,\Gamma(k + \nu + 1)}\left(\dfrac{x}{2}\right)^{2k+\nu}</span> <span class="exam-errata">（勘误：原文求和下标误写为 <span class="tex-math">l = 0</span>，应为 <span class="tex-math">k = 0</span>。）</span></p>
<p>Bessel 函数的母函数：<span class="tex-math">\mathrm{e}^{\frac{x}{2}(\zeta - \zeta^{-1})} = \displaystyle\sum_{n=-\infty}^{+\infty} J_n(x)\zeta^n</span>；Bessel 函数在三类边界条件下的模平方：<span class="tex-math">N_{\nu 1n}^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a)</span>，<span class="tex-math">N_{\nu 2n}^2 = \dfrac{1}{2}\!\left[a^2 - \dfrac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a)</span>，<span class="tex-math">N_{\nu 3n}^2 = \dfrac{1}{2}\!\left[a^2 - \dfrac{\nu^2}{\omega_{2n}^2} + \dfrac{a^2 \alpha^2}{\beta^2 \omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a)</span>。<span class="exam-errata">（勘误：原文 <span class="tex-math">N_{\nu 3n}^2</span> 中误写为 <span class="tex-math">\omega_{2n}^2</span>，应为 <span class="tex-math">\omega_{3n}^2</span>。）</span></p>
<p>Bessel 函数满足的微分关系和递推公式：<span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}x}(x^\nu J_\nu(x)) = x^\nu J_{\nu-1}(x)</span>，<span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}x}\!\left(\dfrac{J_\nu(x)}{x^\nu}\right) = -\dfrac{J_{\nu+1}(x)}{x^\nu}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>傅里叶变换和逆变换：<span class="tex-math">\mathcal{F}[f](\lambda) = \displaystyle\int_{-\infty}^{+\infty} f(x)\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}x</span>；<span class="tex-math">\mathcal{F}^{-1}[F](x) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} F(\lambda)\mathrm{e}^{-\mathrm{i}\lambda x}\,\mathrm{d}\lambda</span>；<span class="tex-math">\mathcal{F}^{-1}[\mathrm{e}^{-\lambda^2}] = \dfrac{1}{2\sqrt{\pi}}\mathrm{e}^{-\frac{x^2}{4}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>拉普拉斯变换：<span class="tex-math">L[f(t)] = \displaystyle\int_0^{+\infty} f(t)\mathrm{e}^{-pt},\ p = \sigma + \mathrm{i}s</span> <span class="exam-errata">（勘误：原文漏写积分微元 <span class="tex-math">\mathrm{d}t</span>。）</span>；<span class="tex-math">L[\mathrm{e}^{\alpha t}] = \dfrac{1}{p - \alpha}</span>，<span class="tex-math">L[t^\alpha] = \dfrac{\Gamma(\alpha + 1)}{p^{\alpha+1}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>拉普拉斯方程 <span class="tex-math">\Delta_3 u = \delta(M)</span> 的基本解：</p>
<p>二维，<span class="tex-math">U(x, y) = -\dfrac{1}{2\pi}\ln\dfrac{1}{r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2}</span>；<span class="exam-errata">（勘误：二维情形方程为 <span class="tex-math">\Delta_2 u = \delta(M)</span>。）</span></p>
<p>三维，<span class="tex-math">U(x, y, z) = -\dfrac{1}{4\pi r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2 + z^2}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Green 第一公式：<span class="tex-math">= \displaystyle\iiint_V u\Delta v\,\mathrm{d}V + \iiint_V \nabla u\nabla v\,\mathrm{d}V</span>。<span class="exam-errata">（勘误：原文漏写左端 <span class="tex-math">\iint_{\partial V} u\frac{\partial v}{\partial n}\,\mathrm{d}S</span>。）</span></p>
<p>Green 第二公式：<span class="tex-math">\displaystyle\iint_{\partial V}\!\left(u\dfrac{\partial v}{\partial n} - v\dfrac{\partial u}{\partial n}\right)\,\mathrm{d}S = \iiint_V (u\Delta v - v\Delta u)\,\mathrm{d}V</span>。</p>
</dd>
</dl>
</div>
