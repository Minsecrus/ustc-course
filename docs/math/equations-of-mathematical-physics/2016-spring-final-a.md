---
title: "2016 年春季学期数学物理方程（A）期末试卷"
---

# 2016 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/pdf/2016-spring-final-a.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2016-spring-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2016-spring-final-a/2016-spring-final-a.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/raw/mathphys-equations-a-collection-2015-2021.pdf)

</div>

## 一（8 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} - x \dfrac{\partial u}{\partial x} = 0, \quad (t &gt; 0) \\[8pt]
u|_{t=0} = x^2 + \mathrm{e}^{7x}.
\end{cases}</span></p>
</div>

## 二（22 分）

<div class="exam-body" v-pre>
<p>已知定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 9 u_{xx} + g(t, x), \quad (t &gt; 0,\ 0 &lt; x &lt; \pi) \\
u_x(t, 0) = u_x(t, \pi) = 0, \\
u(0, x) = 0,\ u_t(0, x) = \psi(x).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>取 <span class="tex-math">g(t, x) = 0</span> 时，求此定解问题的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>取 <span class="tex-math">\psi(x) = 0</span>，<span class="tex-math">g(t, x) = f(t, x)\delta(t - t_0)</span> 时，求此定解问题的解。<span class="tex-math">(t_0 &gt; 0)</span></p>
</dd>
</dl>
</div>

## 三（14 分）

<div class="exam-body" v-pre>
<p>用分离变量法求以下固有值问题的所有的固有值 <span class="tex-math">\lambda</span> 和固有函数： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u + \lambda u = 0, \quad (r = \sqrt{x^2 + y^2} &lt; 1) \\
u|_{r=1} = 0.
\end{cases}</span></p>
</div>

## 四（6 分）

<div class="exam-body" v-pre>
<p>把方程 <span class="tex-math">(1 - x^2) y'' - x y' + \lambda y = 0</span> 化为 Sturm–Liouville 型方程。<span class="tex-math">(-1 &lt; x &lt; 1)</span></p>
</div>

## 五（14 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r, \theta, \varphi)</span> 为球坐标 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, \quad (r &lt; 4,\ 0 &lt; \theta &lt; \pi,\ 0 \le \varphi \le 2\pi) \\
u|_{r=4} = 16 + 2\cos^2 \theta.
\end{cases}</span></p>
</div>

## 六（10 分）

<div class="exam-body" v-pre>
<p>已知球外区域 <span class="tex-math">V = \{(x, y, z) \mid \sqrt{x^2 + y^2 + z^2} &gt; R &gt; 0\}</span>，求出 <span class="tex-math">V</span> 内泊松方程（场位方程）第一边值问题的格林函数。</p>
</div>

## 七（16 分）

<div class="exam-body" v-pre>
<p>考虑初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = a^2 u_{xx} + b (u_x)^2 + c u_y, \quad (t &gt; 0,\ a &gt; 0,\ -\infty &lt; x, y &lt; +\infty) \\
u|_{t=0} = \varphi(x, y).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">b = 0</span> 时，求此初值问题的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">b \ne 0</span> 时，求此初值问题的解。</p>
</dd>
</dl>
</div>

## 八（10 分）

<div class="exam-body" v-pre>
<p>把以下方程化为标准型： <span class="tex-math tex-display">x^5 (t^2 u_{tt} + t u_t) - x u_{xx} + a u_x = 0, \quad (xt \ne 0)</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>极坐标系：<span class="tex-math">\Delta_2 u = \dfrac{\partial^2 u}{\partial r^2} + \dfrac{1}{r}\dfrac{\partial u}{\partial r} + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\!\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>称二阶常微分方程：<span class="tex-math">[k(x)X'(x)]' - q(x)X(x) + \lambda\rho(x)X(x) = 0</span> 为 Sturm–Liouville 型方程。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>Bessel 方程 <span class="tex-math">x^2 y'' + x y' + (\lambda x^2 - \nu^2) y = 0</span>，<span class="tex-math">\nu \ge 0</span> 通解为 <span class="tex-math">y = A J_\nu(x) + B N_\nu(x)</span>（原文如此），</p>
<p><span class="tex-math">N_\nu(x)</span> 在 <span class="tex-math">x = 0</span> 无界，若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 1}^2 = \|J_\nu(\omega x)\|_1^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega a)</span>。</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J'_\nu(\omega a) = 0</span> 的一个非负根，则有模平方 <span class="tex-math">N_{\nu 2}^2 = \|J_\nu(\omega x)\|_2^2 = \dfrac{1}{2}\!\left[a^2 - \dfrac{\nu^2}{\omega^2}\right] J_\nu^2(\omega a)</span>。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\mathrm{d}^n}{\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \dots</span>，母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x) t^n</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p><span class="tex-math">F^{-1}[\mathrm{e}^{-a^2\lambda^2 t}] = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} \mathrm{e}^{-a^2\lambda^2 t} \mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\!\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
</dl>
</div>
